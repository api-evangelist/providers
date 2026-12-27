---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 73
  human_in_the_loop: 10
  name: systemd Agentic Access
  operation_count: 100
  slug: systemd-agentic-access
  summary_line: 100 operations · 73 acting · 10 human-in-the-loop
api_count: 7
apis:
- description: D-Bus API of systemd-localed for getting and setting the system locale, X11 keymap, and console keymap.
  name: systemd-localed (org.freedesktop.locale1)
  slug: org-freedesktop-locale1
- description: D-Bus API of systemd-timedated for getting and setting the system time, timezone, NTP enablement, and RTC-in-local-time policy.
  name: systemd-timedated (org.freedesktop.timedate1)
  slug: org-freedesktop-timedate1
- description: D-Bus API of systemd-timesyncd exposing the current NTP server, peers, root delay/dispersion, and synchronization status.
  name: systemd-timesyncd (org.freedesktop.timesync1)
  slug: org-freedesktop-timesync1
- description: D-Bus API of systemd-homed for managing portable, encrypted user home directories (LUKS, btrfs subvol, fscrypt, CIFS, directory) including create/remove/update/list operations, activation, authenticat
  name: systemd-homed (org.freedesktop.home1)
  slug: org-freedesktop-home1
- description: D-Bus API of systemd-importd for importing, exporting, downloading, listing, and removing container/VM machine images (tar, raw, dkr/OCI, qcow2) used by machined and portable services.
  name: systemd-importd (org.freedesktop.import1)
  slug: org-freedesktop-import1
- description: D-Bus API of systemd-oomd, the userspace out-of-memory killer that uses cgroup v2 PSI signals to kill cgroups under memory or swap pressure. Exposes per-slice/cgroup state and policy.
  name: systemd-oomd (org.freedesktop.oom1)
  slug: org-freedesktop-oom1
- description: D-Bus API of systemd-portabled for attaching/detaching portable service images, listing attached images, inspecting them, and managing their lifecycle on the host.
  name: systemd-portabled (org.freedesktop.portable1)
  slug: org-freedesktop-portable1
- description: D-Bus API of systemd-sysupdated for transactional A/B updates of system/host/portable/container images using systemd-sysupdate transfers, including target enumeration, version listing, and update jobs
  name: systemd-sysupdated (org.freedesktop.sysupdate1)
  slug: org-freedesktop-sysupdate1
- description: Generic D-Bus interface that systemd daemons (and other services) implement to expose runtime log level and log target configuration. Allows tools like systemd-analyze to change verbosity without rest
  name: LogControl1 (org.freedesktop.LogControl1)
  slug: org-freedesktop-logcontrol1
- baseURL: dbus:org.freedesktop.systemd1
  baseurl_source: declared
  description: The Boot API from systemd — 1 operation(s) for boot.
  name: systemd Boot API
  slug: systemd-boot-api
- baseURL: dbus:org.freedesktop.systemd1
  baseurl_source: declared
  description: The Cache API from systemd — 2 operation(s) for cache.
  name: systemd Cache API
  slug: systemd-cache-api
- baseURL: dbus:org.freedesktop.systemd1
  baseurl_source: declared
  description: Transient unit creation and cgroup-backed resource control.
  name: systemd Cgroups API
  slug: systemd-cgroups-api
- baseURL: dbus:org.freedesktop.systemd1
  baseurl_source: declared
  description: The Configuration API from systemd — 11 operation(s) for configuration.
  name: systemd Configuration API
  slug: systemd-configuration-api
- baseURL: dbus:org.freedesktop.systemd1
  baseurl_source: declared
  description: The Credentials API from systemd — 2 operation(s) for credentials.
  name: systemd Credentials API
  slug: systemd-credentials-api
- baseURL: dbus:org.freedesktop.systemd1
  baseurl_source: declared
  description: The Hostname API from systemd — 3 operation(s) for hostname.
  name: systemd Hostname API
  slug: systemd-hostname-api
- baseURL: dbus:org.freedesktop.systemd1
  baseurl_source: declared
  description: The Image API from systemd — 1 operation(s) for image.
  name: systemd Image API
  slug: systemd-image-api
- baseURL: dbus:org.freedesktop.systemd1
  baseurl_source: declared
  description: The Images API from systemd — 4 operation(s) for images.
  name: systemd Images API
  slug: systemd-images-api
- baseURL: dbus:org.freedesktop.systemd1
  baseurl_source: declared
  description: The Inhibitors API from systemd — 1 operation(s) for inhibitors.
  name: systemd Inhibitors API
  slug: systemd-inhibitors-api
- baseURL: dbus:org.freedesktop.systemd1
  baseurl_source: declared
  description: Pending and active jobs scheduled by the Manager.
  name: systemd Jobs API
  slug: systemd-jobs-api
- baseURL: dbus:org.freedesktop.systemd1
  baseurl_source: declared
  description: The Links API from systemd — 7 operation(s) for links.
  name: systemd Links API
  slug: systemd-links-api
- baseURL: dbus:org.freedesktop.systemd1
  baseurl_source: declared
  description: The Machine Info API from systemd — 4 operation(s) for machine info.
  name: systemd Machine Info API
  slug: systemd-machine-info-api
- baseURL: dbus:org.freedesktop.systemd1
  baseurl_source: declared
  description: The Machines API from systemd — 7 operation(s) for machines.
  name: systemd Machines API
  slug: systemd-machines-api
- baseURL: dbus:org.freedesktop.systemd1
  baseurl_source: declared
  description: The Manager API from systemd — 12 operation(s) for manager.
  name: systemd Manager API
  slug: systemd-manager-api
- baseURL: dbus:org.freedesktop.systemd1
  baseurl_source: declared
  description: The PCR API from systemd — 1 operation(s) for pcr.
  name: systemd PCR API
  slug: systemd-pcr-api
- baseURL: dbus:org.freedesktop.systemd1
  baseurl_source: declared
  description: The Power API from systemd — 5 operation(s) for power.
  name: systemd Power API
  slug: systemd-power-api
- baseURL: dbus:org.freedesktop.systemd1
  baseurl_source: declared
  description: The Resolution API from systemd — 4 operation(s) for resolution.
  name: systemd Resolution API
  slug: systemd-resolution-api
- baseURL: dbus:org.freedesktop.systemd1
  baseurl_source: declared
  description: The Resolve API from systemd — 1 operation(s) for resolve.
  name: systemd Resolve API
  slug: systemd-resolve-api
- baseURL: dbus:org.freedesktop.systemd1
  baseurl_source: declared
  description: The Seats API from systemd — 1 operation(s) for seats.
  name: systemd Seats API
  slug: systemd-seats-api
- baseURL: dbus:org.freedesktop.systemd1
  baseurl_source: declared
  description: The Sessions API from systemd — 5 operation(s) for sessions.
  name: systemd Sessions API
  slug: systemd-sessions-api
- baseURL: dbus:org.freedesktop.systemd1
  baseurl_source: declared
  description: System state introspection.
  name: systemd Snapshots API
  slug: systemd-snapshots-api
- baseURL: dbus:org.freedesktop.systemd1
  baseurl_source: declared
  description: The Unit API from systemd — 2 operation(s) for unit.
  name: systemd Unit API
  slug: systemd-unit-api
- baseURL: dbus:org.freedesktop.systemd1
  baseurl_source: declared
  description: Unit lifecycle and enumeration.
  name: systemd Units API
  slug: systemd-units-api
- baseURL: dbus:org.freedesktop.systemd1
  baseurl_source: declared
  description: The UserDatabase API from systemd — 3 operation(s) for userdatabase.
  name: systemd UserDatabase API
  slug: systemd-userdatabase-api
- baseURL: dbus:org.freedesktop.systemd1
  baseurl_source: declared
  description: The Users API from systemd — 3 operation(s) for users.
  name: systemd Users API
  slug: systemd-users-api
artifact_total: 88
collections:
- collection_type: open
  name: systemd-hostnamed (org.freedesktop.hostname1)
  slug: open-hostname1
- collection_type: open
  name: systemd-logind (org.freedesktop.login1)
  slug: open-login1
- collection_type: open
  name: systemd-machined (org.freedesktop.machine1)
  slug: open-machine1
- collection_type: open
  name: systemd-networkd (org.freedesktop.network1)
  slug: open-network1
- collection_type: open
  name: systemd-resolved (org.freedesktop.resolve1)
  slug: open-resolve1
- collection_type: open
  name: systemd-hostnamed (org.freedesktop.hostname1) Boot API
  slug: open-systemd-boot-api
- collection_type: open
  name: systemd-hostnamed (org.freedesktop.hostname1) Boot Cache API
  slug: open-systemd-cache-api
- collection_type: open
  name: systemd-hostnamed (org.freedesktop.hostname1) Boot Cgroups API
  slug: open-systemd-cgroups-api
- collection_type: open
  name: systemd-hostnamed (org.freedesktop.hostname1) Boot Configuration API
  slug: open-systemd-configuration-api
- collection_type: open
  name: systemd-hostnamed (org.freedesktop.hostname1) Boot Credentials API
  slug: open-systemd-credentials-api
- collection_type: open
  name: systemd-hostnamed (org.freedesktop.hostname1) Boot Hostname API
  slug: open-systemd-hostname-api
- collection_type: open
  name: systemd-hostnamed (org.freedesktop.hostname1) Boot Image API
  slug: open-systemd-image-api
- collection_type: open
  name: systemd-hostnamed (org.freedesktop.hostname1) Boot Images API
  slug: open-systemd-images-api
- collection_type: open
  name: systemd-hostnamed (org.freedesktop.hostname1) Boot Inhibitors API
  slug: open-systemd-inhibitors-api
- collection_type: open
  name: systemd-hostnamed (org.freedesktop.hostname1) Boot Jobs API
  slug: open-systemd-jobs-api
- collection_type: open
  name: systemd-hostnamed (org.freedesktop.hostname1) Boot Links API
  slug: open-systemd-links-api
- collection_type: open
  name: systemd-hostnamed (org.freedesktop.hostname1) Boot Machine Info API
  slug: open-systemd-machine-info-api
- collection_type: open
  name: systemd-hostnamed (org.freedesktop.hostname1) Boot Machines API
  slug: open-systemd-machines-api
- collection_type: open
  name: systemd-hostnamed (org.freedesktop.hostname1) Boot Manager API
  slug: open-systemd-manager-api
- collection_type: open
  name: systemd-hostnamed (org.freedesktop.hostname1) Boot PCR API
  slug: open-systemd-pcr-api
- collection_type: open
  name: systemd-hostnamed (org.freedesktop.hostname1) Boot Power API
  slug: open-systemd-power-api
- collection_type: open
  name: systemd-hostnamed (org.freedesktop.hostname1) Boot Resolution API
  slug: open-systemd-resolution-api
- collection_type: open
  name: systemd-hostnamed (org.freedesktop.hostname1) Boot Resolve API
  slug: open-systemd-resolve-api
- collection_type: open
  name: systemd-hostnamed (org.freedesktop.hostname1) Boot Seats API
  slug: open-systemd-seats-api
- collection_type: open
  name: systemd-hostnamed (org.freedesktop.hostname1) Boot Sessions API
  slug: open-systemd-sessions-api
- collection_type: open
  name: systemd-hostnamed (org.freedesktop.hostname1) Boot Snapshots API
  slug: open-systemd-snapshots-api
- collection_type: open
  name: systemd-hostnamed (org.freedesktop.hostname1) Boot Unit API
  slug: open-systemd-unit-api
- collection_type: open
  name: systemd-hostnamed (org.freedesktop.hostname1) Boot Units API
  slug: open-systemd-units-api
- collection_type: open
  name: systemd-hostnamed (org.freedesktop.hostname1) Boot UserDatabase API
  slug: open-systemd-userdatabase-api
- collection_type: open
  name: systemd-hostnamed (org.freedesktop.hostname1) Boot Users API
  slug: open-systemd-users-api
- collection_type: open
  name: systemd Manager (org.freedesktop.systemd1)
  slug: open-systemd1
- collection_type: open
  name: systemd Varlink Interfaces (io.systemd.*)
  slug: open-varlink
common:
- group: other
  href: https://artifacts.apis.io/systemd/capabilities/systemd-capability-edges.yml
  title: systemd Business Capability Map
  type: CapabilityMap
  url: capabilities/systemd-capability-edges.yml
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/systemd/systemd/blob/main/docs/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/systemd/systemd/blob/main/docs/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/systemd/agentic-access/systemd-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/systemd-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/systemd/security/systemd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/systemd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://systemd.io
- group: docs
  title: ''
  type: Documentation
  url: https://www.freedesktop.org/software/systemd/man/latest/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/systemd
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/systemd/systemd
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/systemd/systemd
- group: commercial
  title: ''
  type: License
  url: https://github.com/systemd/systemd/blob/main/LICENSES/LGPL-2.1-or-later.txt
- group: commercial
  title: ''
  type: License
  url: https://github.com/systemd/systemd/blob/main/LICENSES/GPL-2.0-or-later.txt
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/systemd/systemd/releases
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/systemd/systemd/blob/main/NEWS
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/systemd/systemd/issues
- group: other
  title: ''
  type: PullRequests
  url: https://github.com/systemd/systemd/pulls
- group: other
  title: ''
  type: MailingList
  url: https://lists.freedesktop.org/mailman/listinfo/systemd-devel
- group: company
  title: ''
  type: Mastodon
  url: https://mastodon.social/@pid_eins
- group: build
  title: ''
  type: Tools
  url: https://www.freedesktop.org/software/systemd/man/latest/systemctl.html
- group: build
  title: ''
  type: Tools
  url: https://www.freedesktop.org/software/systemd/man/latest/journalctl.html
- group: build
  title: ''
  type: Tools
  url: https://www.freedesktop.org/software/systemd/man/latest/networkctl.html
- group: build
  title: ''
  type: Tools
  url: https://www.freedesktop.org/software/systemd/man/latest/resolvectl.html
- group: build
  title: ''
  type: Tools
  url: https://www.freedesktop.org/software/systemd/man/latest/loginctl.html
- group: build
  title: ''
  type: Tools
  url: https://www.freedesktop.org/software/systemd/man/latest/machinectl.html
- group: build
  title: ''
  type: Tools
  url: https://www.freedesktop.org/software/systemd/man/latest/hostnamectl.html
- group: build
  title: ''
  type: Tools
  url: https://www.freedesktop.org/software/systemd/man/latest/timedatectl.html
- group: build
  title: ''
  type: Tools
  url: https://www.freedesktop.org/software/systemd/man/latest/localectl.html
- group: build
  title: ''
  type: Tools
  url: https://www.freedesktop.org/software/systemd/man/latest/busctl.html
- group: build
  title: ''
  type: Tools
  url: https://www.freedesktop.org/software/systemd/man/latest/varlinkctl.html
- group: build
  title: ''
  type: Tools
  url: https://www.freedesktop.org/software/systemd/man/latest/bootctl.html
- group: build
  title: ''
  type: Tools
  url: https://www.freedesktop.org/software/systemd/man/latest/homectl.html
- group: build
  title: ''
  type: Tools
  url: https://www.freedesktop.org/software/systemd/man/latest/coredumpctl.html
- group: build
  title: ''
  type: Tools
  url: https://www.freedesktop.org/software/systemd/man/latest/oomctl.html
- group: build
  title: ''
  type: Tools
  url: https://www.freedesktop.org/software/systemd/man/latest/portablectl.html
- group: build
  title: ''
  type: Tools
  url: https://www.freedesktop.org/software/systemd/man/latest/importctl.html
- group: build
  title: ''
  type: Tools
  url: https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html
- group: build
  title: ''
  type: SDKs
  url: https://www.freedesktop.org/software/systemd/man/latest/sd-bus.html
- group: build
  title: ''
  type: SDKs
  url: https://www.freedesktop.org/software/systemd/man/latest/sd-varlink.html
- group: build
  title: ''
  type: SDKs
  url: https://www.freedesktop.org/software/systemd/man/latest/sd-journal.html
- group: build
  title: ''
  type: SDKs
  url: https://www.freedesktop.org/software/systemd/man/latest/sd-event.html
- group: design
  href: https://artifacts.apis.io/systemd/vocabulary/systemd-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/systemd-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/systemd/json-ld/systemd-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/systemd-context.jsonld
created: '2026-05-23'
description: systemd is a suite of basic building blocks for a Linux system. It runs as PID 1 and is the system and service manager that bootstraps the rest of the userspace, supervises long-running services, and exposes a coordinated set of D-Bus and Varlink IPC interfaces for managing services (systemd1), users and sessions (logind), network interfaces (networkd), name resolution (resolved), containers/VMs (machined), home directories (homed), boot entries (boot1/sysupdate1), system hostname/locale/timedate, OOM protection (oomd), portable services, and image imports. The project also publishes a stable command-line surface (systemctl, journalctl, networkctl, resolvectl, loginctl, machinectl, hostnamectl, timedatectl, localectl, busctl, varlinkctl, bootctl, homectl, coredumpctl, oomctl, portablectl, importctl, systemd-analyze and more). systemd is dual-licensed (LGPL-2.1-or-later for libraries and most code, GPL-2.0-or-later for select tools) and developed openly on GitHub at systemd/systemd.
examples:
- key_count: 4
  name: Login1 Inhibit Example
  slug: login1-inhibit-example
- key_count: 3
  name: Login1 Listsessions Example
  slug: login1-listsessions-example
- key_count: 3
  name: Machine1 Listmachines Example
  slug: machine1-listmachines-example
- key_count: 3
  name: Network1 Listlinks Example
  slug: network1-listlinks-example
- key_count: 4
  name: Resolve1 Resolvehostname Example
  slug: resolve1-resolvehostname-example
- key_count: 3
  name: Systemd1 Listunits Example
  slug: systemd1-listunits-example
- key_count: 4
  name: Systemd1 Starttransient Example
  slug: systemd1-starttransient-example
- key_count: 4
  name: Systemd1 Startunit Example
  slug: systemd1-startunit-example
- key_count: 4
  name: Varlink Credentials Encrypt Example
  slug: varlink-credentials-encrypt-example
- key_count: 4
  name: Varlink Userdb Getuser Example
  slug: varlink-userdb-getuser-example
image: https://systemd.io/assets/systemd-logo.svg
json_schemas:
- name: logind Session
  property_count: 10
  slug: login1-session
- name: machined Machine
  property_count: 7
  slug: machine1-machine
- name: networkd Link
  property_count: 8
  slug: network1-link
- name: systemd Job
  property_count: 6
  slug: systemd1-job
- name: systemd Unit
  property_count: 10
  slug: systemd1-unit
- name: systemd JSON User Record (partial)
  property_count: 19
  slug: varlink-user-record
json_structures:
- name: systemd Structure
  property_count: 1
  slug: systemd-structure
jsonld:
- class_count: 32
  name: Systemd Context
  property_count: 0
  slug: systemd-context
layout: provider
modified: '2026-05-23'
name: systemd
nav: Providers
network: true
overview: 'systemd publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Boot API, Cache API, Cgroups API, and 31 more. Tagged areas include Boot, Cgroups, Containers, D-Bus, and Init.


  The systemd catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  systemd''s developer surface includes documentation, release notes, changelog, tooling, and 38 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: systemd — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: systemd-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: systemd API Rules
  rule_count: 8
  severity_counts:
    error: 3
    hint: 1
    info: 0
    warn: 4
  slug: systemd-rules
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    - against: base
      contribution: 3.48
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.42
  coverage:
    artifact_dirs: 16
    catalog_earned: 54.0
    catalog_earned_first_party: 0.0
    catalog_gap: 61.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 27.3
    contract_quality: 51.0
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 65.0
  previous_composite: 31.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 25
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/systemd/systemd-2026-06-20T194839.png
security:
- kind: domain-security
  name: systemd Domain Security
  slug: systemd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: systemd
tags:
- Boot
- Cgroups
- Containers
- D-Bus
- Init
- IPC
- Journals
- Linux
- Logging
- Networks
- Open Source
- PID 1
- Service Manager
- System
- systemd
- Varlink
website: https://systemd.io
---
