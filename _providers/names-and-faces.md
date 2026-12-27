---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/names-and-faces/plans/names-and-faces-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/names-and-faces-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/names-and-faces/hosts/names-and-faces-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/names-and-faces-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.namesandfaces.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.namesandfaces.com/pricing
- group: auth
  href: https://artifacts.apis.io/names-and-faces/security/names-and-faces-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/names-and-faces-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.namesandfaces.com
coverage:
  checked: '2026-12-23'
  detail: No OpenAPI or other machine-readable contract found at known API hosts.
  evidence:
  - status: 404
    url: https://api.namesandfaces.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Names & Faces provides a visual employee directory that helps teams put names to faces, fostering stronger workplace connections. Built for growing companies and distributed teams, the platform offers clear, searchable profiles with photos and contact details, enabling easier collaboration and onboarding. It aims to improve internal communication and culture by making it simple to recognize colleagues across locations.
image: https://framerusercontent.com/assets/cw9clrjTycjJTn00fFBOXnkcep0.jpg
layout: provider
modified: '2026-12-23'
name: Names & Faces
nav: Providers
network: true
overview: 'Names & Faces is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Directory, Employee, Collaboration, and Human Resources.


  Names & Faces'' developer surface includes pricing and 5 more developer resources.'
plans:
- name: Names & Faces Plans Pricing
  plan_count: 1
  slug: names-and-faces-plans-pricing
random_paper: 3
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.94
      facet: regulatory
      mean: 18.8
      score: 5.9
      weight: 0.15
    base: 11.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.69
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Names & Faces Domain Security
  slug: names-and-faces-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: names-and-faces
tags:
- Company
- Directory
- Employee
- Collaboration
- Human Resources
website: http://www.namesandfaces.com
---
