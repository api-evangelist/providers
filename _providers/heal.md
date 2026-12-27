---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.heal.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.centerwell.com/ — a different registrable domain (heal.com -> centerwell.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/heal/security/heal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.heal.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getheal
- group: other
  title: ''
  type: ParentCompany
  url: https://www.centerwell.com/
coverage:
  checked: '2026-08-22'
  detail: 'Heal was fully absorbed into Humana''s CenterWell brand and no longer operates as an independent company: every path on heal.com now 301-redirects to centerwell.com, no developer, docs or status host exists (all subdomains resolve on a wildcard into the same redirect), and the one surviving technical host, api.heal.com, is a blanket HTTP 401 gateway that returns the identical 58-byte NOT_AUTHORIZED body for invented paths as for real ones.'
  evidence:
  - status: 301
    url: https://www.heal.com/
  - status: 401
    url: https://api.heal.com/openapi.json
  - status: 401
    url: https://api.heal.com/.well-known/agent-card.json
  - status: 301
    url: https://www.heal.com/.well-known/security.txt
  - status: 200
    url: https://github.com/getheal
  reason: defunct
  state: none
created: '2026-08-22'
description: 'Heal (legally Get Heal, Inc.) was a Los Angeles based in-home primary care practice founded in 2014 that delivered on-demand doctor house calls, one-touch telemedicine, telepsychology and remote patient monitoring, aimed largely at Medicare Advantage members. Humana took a $100M stake in the company in July 2020 and then acquired it outright, folding the practice into its CenterWell primary care brand. Heal never ran a public developer program: it published no OpenAPI, no developer portal and no SDKs. As of this profile heal.com issues a 301 redirect to centerwell.com for every path, and the one surviving technical host, api.heal.com, answers every request with a blanket HTTP 401.'
image: https://avatars.githubusercontent.com/u/40704705?v=4
layout: provider
modified: '2026-08-22'
name: Heal
nav: Providers
network: true
overview: Heal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Telehealth, and Primary Care.
random_paper: 10
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 12.1
      score: 3.4
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.14
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 4.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/heal/heal-2026-09-02T145713.png
security:
- kind: domain-security
  name: Heal Domain Security
  slug: heal-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: heal
tags:
- Company
- Health
- Healthcare
- Telehealth
- Primary Care
- Remote Patient Monitoring
- Medicare
- Home Care
- Acquired
website: https://www.heal.com/
---
