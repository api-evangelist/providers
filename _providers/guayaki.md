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
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Guayaki (Yerba Madre) accessible via GraphQL at https://yerbamadre.com/api/graphql.
  name: Guayaki API
  slug: guayaki-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: agent
  href: https://artifacts.apis.io/guayaki/llms/guayaki-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/guayaki-llms.txt
- group: agent
  href: https://artifacts.apis.io/guayaki/well-known/guayaki-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/guayaki-well-known.yml
- group: other
  href: https://artifacts.apis.io/guayaki/hosts/guayaki-hosts.yml
  title: ''
  type: Hosts
  url: hosts/guayaki-hosts.yml
- group: other
  href: https://artifacts.apis.io/guayaki/vendors/guayaki-vendors.yml
  title: ''
  type: Vendors
  url: vendors/guayaki-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://yerbamadre.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yerbamadre.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://yerbamadre.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/guayaki/security/guayaki-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/guayaki-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/guayaki/security/guayaki-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/guayaki-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yerbamadre.com
coverage:
  checked: '2026-12-03'
  detail: The main site renders only a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://yerbamadre.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Guayaki, operating under the brand Yerba Madre, is a Certified B Corporation focused on regenerative agriculture and sustainable yerba mate products. The company sources organic, fair‑trade yerba mate, supports reforestation in the Atlantic Forest, and offers a range of ready‑to‑drink and loose‑leaf beverages. It emphasizes community, environmental stewardship, and social purpose, aiming to create net‑positive impact across its supply chain and consumer base.
image: http://yerbamadre.com/cdn/shop/files/YerbaMadre_SocialSharing.png?v=1746067705
layout: provider
modified: '2026-12-02'
name: Guayaki
nav: Providers
network: true
overview: Guayaki is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Beverages, Sustainability, Regenerative Agriculture, and Yerba-Mate.
random_paper: 27
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 11.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.09
  coverage:
    artifact_dirs: 10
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
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/guayaki/guayaki-2026-12-08T213541.png
security:
- kind: domain-security
  name: Guayaki Domain Security
  slug: guayaki-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Guayaki Vulnerability Disclosure
  slug: guayaki-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: guayaki
tags:
- Company
- Beverages
- Sustainability
- Regenerative Agriculture
- Yerba-Mate
- Certified-B-Corp
website: https://yerbamadre.com
---
