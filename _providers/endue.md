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
api_count: 1
apis:
- description: Endue platform API (no public machine‑readable specification found).
  name: Endue API
  slug: endue-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/endue/hosts/endue-hosts.yml
  title: ''
  type: Hosts
  url: hosts/endue-hosts.yml
- group: other
  href: https://artifacts.apis.io/endue/vendors/endue-vendors.yml
  title: ''
  type: Vendors
  url: vendors/endue-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/enduesoftware
- group: auth
  href: https://artifacts.apis.io/endue/security/endue-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/endue-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.enduesoftware.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/enduesoftware
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.enduesoftware.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.enduesoftware.com/terms
coverage:
  checked: '2026-12-01'
  detail: No public OpenAPI, AsyncAPI, GraphQL, or other contract discovered on the provider's documented sites.
  evidence:
  - status: 200
    url: https://www.enduesoftware.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Endue provides a cloud‑based platform that streamlines infusion operations for home infusion pharmacies and healthcare providers. The software automates patient intake, order management, inventory tracking, medication dispensing, and embedded communication, helping operators reduce administrative burdens, improve patient outcomes, and focus on care rather than clicks. Endue integrates with major EMR systems such as Epic and NextGen and supports HL7 and API connections, offering HIPAA‑ and SOC 2‑compliant security on Google Cloud.
image: https://cdn.prod.website-files.com/6467c9f5e6e8fff19fe9d9d9/646bd98349e4745d93f17a5f_Gl.jpg
layout: provider
modified: '2026-12-01'
name: Endue
nav: Providers
network: true
overview: Endue is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Infusion, Software-as-a-Service, and Platform.
random_paper: 9
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 9.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.22
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 9.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Endue Domain Security
  slug: endue-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: endue
tags:
- Company
- Healthcare
- Infusion
- Software-as-a-Service
- Platform
website: https://www.enduesoftware.com/
---
