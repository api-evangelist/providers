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
- description: API documentation for Forever Labs services as described in the developer guide.
  name: Forever Labs API
  slug: forever-labs-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/foreverlabs/llms/foreverlabs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foreverlabs-llms.txt
- group: other
  href: https://artifacts.apis.io/foreverlabs/hosts/foreverlabs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/foreverlabs-hosts.yml
- group: other
  href: https://artifacts.apis.io/foreverlabs/vendors/foreverlabs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/foreverlabs-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.foreverlabs.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.foreverlabs.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.foreverlabs.com/articles/media
- group: start
  title: ''
  type: Login
  url: https://www.foreverlabs.com/client/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.foreverlabs.com/guides/skin
- group: company
  title: ''
  type: Blog
  url: https://www.foreverlabs.com/articles/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ForeverLabs
- group: auth
  href: https://artifacts.apis.io/foreverlabs/security/foreverlabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foreverlabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.foreverlabs.com
coverage:
  checked: '2026-12-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, or gRPC contract found on any discovered host.
  evidence:
  - status: 0
    url: https://api.foreverlabs.com/openapi.json
  - status: 0
    url: https://api.foreverlabs.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Forever Labs provides cryopreservation and storage services for blood, stem cells, and other biological samples, enabling individuals to preserve their cellular material for future medical use, research, or personal health. The company emphasizes longevity, regenerative medicine, and personalized bio‑vault solutions, offering ISO‑accredited facilities and 24/7 access to stored samples. Their platform integrates with health data services and offers secure, compliant handling of personal biological information.
image: https://www.foreverlabs.com/img/og-image.jpg
layout: provider
modified: '2026-12-01'
name: Forever Labs
nav: Providers
network: true
overview: 'Forever Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Biotechnology, Cryopreservation, Longevity, and Personal Bio Vault.


  Forever Labs'' developer surface includes documentation, engineering blog, and 10 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 15.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.58
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.6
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
screenshot: https://apis.io/screenshots/foreverlabs/foreverlabs-2026-12-08T210439.png
security:
- kind: domain-security
  name: Forever Labs Domain Security
  slug: foreverlabs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: foreverlabs
tags:
- Healthcare
- Biotechnology
- Cryopreservation
- Longevity
- Personal Bio Vault
website: https://www.foreverlabs.com
---
