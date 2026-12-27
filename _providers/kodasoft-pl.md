---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/kodasoft-pl/authentication/kodasoft-pl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kodasoft-pl-authentication.yml
- group: agent
  href: https://artifacts.apis.io/kodasoft-pl/llms/kodasoft-pl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kodasoft-pl-llms.txt
- group: other
  href: https://artifacts.apis.io/kodasoft-pl/hosts/kodasoft-pl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kodasoft-pl-hosts.yml
- group: other
  href: https://artifacts.apis.io/kodasoft-pl/vendors/kodasoft-pl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kodasoft-pl-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.kodasoft.pl/pl/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.kodasoft.pl/docs/pl/getting-started
- group: auth
  href: https://artifacts.apis.io/kodasoft-pl/security/kodasoft-pl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kodasoft-pl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kodasoft.pl
- group: docs
  title: ''
  type: Documentation
  url: https://www.kodasoft.pl/docs/en
- group: docs
  title: ''
  type: APIReference
  url: https://www.kodasoft.pl/docs/en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kodasoft.pl/pl/polityka-prywatnosci
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.kodasoft.pl
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-07'
description: KodaSoft provides Opero, a low-code BPM platform that enables organizations to design, automate, and manage business processes, documents, and workflows within a single data model. Opero offers no-code application building, AI‑driven automation, role‑based permissions, and integrated analytics, allowing teams to collaborate securely while maintaining compliance and data integrity across departments.
image: https://www.kodasoft.pl/og-image.png
layout: provider
modified: '2026-12-07'
name: KodaSoft
nav: Providers
network: true
overview: 'KodaSoft is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Business Process Management, Low-Code, Automation, and Workflows.


  KodaSoft''s developer surface includes authentication, engineering blog, getting-started guide, documentation, API reference, and 6 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 15.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.08
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 41.9
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kodasoft-pl/kodasoft-pl-2026-12-08T223207.png
security:
- kind: authentication
  name: KodaSoft Authentication
  slug: kodasoft-pl-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: KodaSoft Domain Security
  slug: kodasoft-pl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kodasoft-pl
tags:
- Company
- Business Process Management
- Low-Code
- Automation
- Workflows
website: https://www.kodasoft.pl
---
