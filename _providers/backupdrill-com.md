---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.7
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: BackupDrill provides a Drill Status API returning the latest restore drill result as JSON.
  name: BackupDrill API
  slug: backupdrill-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/backupdrill-com/plans/backupdrill-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/backupdrill-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/backupdrill-com/cli/backupdrill-com-cli.yml
  title: ''
  type: CLI
  url: cli/backupdrill-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/backupdrill-com/changelog/backupdrill-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/backupdrill-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/backupdrill-com/llms/backupdrill-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/backupdrill-com-llms.txt
- group: other
  href: https://artifacts.apis.io/backupdrill-com/hosts/backupdrill-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/backupdrill-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/backupdrill-com/vendors/backupdrill-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/backupdrill-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://backupdrill.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://backupdrill.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://backupdrill.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://backupdrill.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://backupdrill.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/backupdrill-com/security/backupdrill-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/backupdrill-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://backupdrill.com
- group: docs
  title: ''
  type: Documentation
  url: https://backupdrill.com/docs/drill-status-api
coverage:
  checked: '2026-12-09'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://backupdrill.com/docs/drill-status-api
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-09'
description: BackupDrill provides automated backup and restore‑drill services for Supabase databases and storage. It stores backups in its own storage or your cloud bucket, runs scheduled restore drills to verify recoverability, and offers a free tier with basic backups plus paid plans with more frequent snapshots, longer retention, and CLI tools. The service includes Prometheus metrics and a MIT‑licensed command‑line interface for managing backups and drills.
image: https://backupdrill.com/opengraph-image?be827281f7e67e11
layout: provider
modified: '2026-12-09'
name: BackupDrill
nav: Providers
network: true
overview: 'BackupDrill is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Backup, Storage, Supabase, Backups, and Restore Drills.


  BackupDrill''s developer surface includes CLI, changelog, pricing, getting-started guide, documentation, and 9 more developer resources.'
plans:
- name: BackupDrill Plans Pricing
  plan_count: 4
  slug: backupdrill-com-plans-pricing
random_paper: 17
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 24.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.45
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BackupDrill Domain Security
  slug: backupdrill-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: backupdrill-com
tags:
- Backup
- Storage
- Supabase
- Backups
- Restore Drills
website: https://backupdrill.com
---
