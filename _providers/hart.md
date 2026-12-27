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
- group: agent
  href: https://artifacts.apis.io/hart/llms/hart-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hart-llms.txt
- group: other
  href: https://artifacts.apis.io/hart/hosts/hart-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hart-hosts.yml
- group: other
  href: https://artifacts.apis.io/hart/vendors/hart-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hart-vendors.yml
- group: build
  href: https://artifacts.apis.io/hart/packages/hart-packages.yml
  title: ''
  type: SDKs
  url: packages/hart-packages.yml
- group: build
  href: https://artifacts.apis.io/hart/packages/hart-packages.yml
  title: ''
  type: Packages
  url: packages/hart-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hart.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://hart.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/hart/security/hart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hart-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hart.com/
coverage:
  checked: '2026-12-03'
  detail: OpenAPI endpoint https://api.hart.com/openapi.json returns HTML instead of a machine‑readable spec
  evidence:
  - status: 200
    url: https://api.hart.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Hart provides a healthcare data accessibility platform that unifies, validates, and activates health information across systems. It serves health systems, payers, ACOs, and clinical research organizations, offering backup, migration, streaming, analytics, and clinical trial management solutions. The platform emphasizes ethical, secure, and interoperable data to improve care, research, and operational efficiency.
image: https://hart.com/hubfs/social-suggested-images/hart.comhs-fshubfs5-1.png
layout: provider
modified: '2026-12-03'
name: Hart
nav: Providers
network: true
overview: 'Hart is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Data Platform, Interoperability, and Electronic Health Records.


  Hart''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 12.1
      score: 6.6
      weight: 0.15
    base: 9.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.9
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hart/hart-2026-12-08T213933.png
security:
- kind: domain-security
  name: Hart Domain Security
  slug: hart-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hart
tags:
- Company
- Healthcare
- Data Platform
- Interoperability
- Electronic Health Records
website: https://hart.com/
---
