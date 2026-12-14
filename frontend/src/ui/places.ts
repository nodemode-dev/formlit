import { api } from '../io/api';

export type System = 'mac' | 'windows' | 'linux';

export interface Volume { mount: string; name: string; filesystem: string; readOnly: boolean; network: boolean; removable: boolean; online: boolean }
export interface PlaceCheck { path: string; exists: boolean; folder: boolean; writable: boolean | null; problem: string | null; volume: Volume | null }

export function system(): System {
  const ua = `${navigator.platform} ${navigator.userAgent}`;
  if (/Win/i.test(ua)) return 'windows';
  if (/Mac|iPhone|iPad/i.test(ua)) return 'mac';
  return 'linux';
}

const EXAMPLES: Record<System, Record<'folder' | 'catalog' | 'drive', string>> = {
  mac: { folder: '/Volumes/Photos Drive/Catalogs', catalog: '/Volumes/Photos Drive/Catalogs/Studio/Studio.fldb', drive: '/Volumes/Photos Drive' },
  windows: { folder: 'D:\\Catalogs', catalog: 'D:\\Catalogs\\Studio\\Studio.fldb', drive: 'D:\\' },
  linux: { folder: '/media/you/Photos Drive/Catalogs', catalog: '/media/you/Photos Drive/Catalogs/Studio/Studio.fldb', drive: '/media/you/Photos Drive' },
};

export function example(kind: 'folder' | 'catalog' | 'drive'): string {
  return EXAMPLES[system()][kind];
}

/** The short line shown beside a drive: what can and cannot be done with it. */
export function driveNote(v: { filesystem?: string; readOnly?: boolean; network?: boolean }): string {
  const fs = (v.filesystem ?? '').toLowerCase();
  if (v.readOnly) return fs.includes('ntfs') && system() === 'mac' ? 'NTFS, read only on a Mac' : 'Read only';
  if (v.network) return 'Network';
  return fs === 'exfat' ? 'exFAT' : fs === 'msdos' || fs === 'vfat' ? 'FAT' : '';
}

export async function checkPlace(path: string, write = true): Promise<PlaceCheck> {
  return api.get<PlaceCheck>(`/api/files/check?path=${encodeURIComponent(path)}&write=${write ? 1 : 0}`);
}
