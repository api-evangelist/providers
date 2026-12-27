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
- description: API for Lifemed services as described in the public documentation.
  name: Lifemed API
  slug: lifemed-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/lifemed/hosts/lifemed-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lifemed-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://lifemed.com/news
- group: auth
  href: https://artifacts.apis.io/lifemed/security/lifemed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lifemed-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lifemed.com/
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://lifemed.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lifemed.com/privacy-notice
- group: operate
  title: ''
  type: Contact
  url: https://lifemed.com/contact
- group: docs
  title: ''
  type: Documentation
  url: https://lifemed.com/who-we-are
coverage:
  checked: '2026-12-06'
  detail: Provider's documentation pages are HTML without any published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://lifemed.com/who-we-are
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Lifemed is a family‑owned long‑term care pharmacy serving skilled nursing, assisted living, psychiatric, and correctional facilities across Northern California. Rebranded in 2023 from Owens Pharmacy, the company provides reliable, cost‑effective medication delivery, clinical support, and compliance services. Founded in 1957, Lifemed emphasizes compassion, local presence, and regulatory adherence, offering HIPAA‑compliant privacy practices and a range of pharmacy solutions for diverse care settings.
image: https://lifemed.com/images/meta/home.jpg
layout: provider
modified: '2026-12-05'
name: Lifemed
nav: Providers
network: true
overview: 'Lifemed is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharmacy, Healthcare, Long-Term Care, and Northern-California.


  Lifemed''s developer surface includes documentation and 7 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 11.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.64
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 9.3
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.6
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/lifemed/lifemed-2026-12-08T224633.png
security:
- kind: domain-security
  name: Lifemed Domain Security
  slug: lifemed-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: lifemed
tags:
- Company
- Pharmacy
- Healthcare
- Long-Term Care
- Northern-California
website: https://lifemed.com/
---
