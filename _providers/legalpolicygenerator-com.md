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
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for generating legal policies via the Legal Policy Generator platform.
  name: Legal Policy Generator API
  slug: legal-policy-generator-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/legalpolicygenerator-com/security/legalpolicygenerator-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/legalpolicygenerator-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/legalpolicygenerator-com/llms/legalpolicygenerator-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/legalpolicygenerator-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/legalpolicygenerator-com/well-known/legalpolicygenerator-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/legalpolicygenerator-com-security.txt
- group: agent
  href: https://artifacts.apis.io/legalpolicygenerator-com/well-known/legalpolicygenerator-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/legalpolicygenerator-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/legalpolicygenerator-com/hosts/legalpolicygenerator-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/legalpolicygenerator-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/legalpolicygenerator-com/vendors/legalpolicygenerator-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/legalpolicygenerator-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legalpolicygenerator.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legalpolicygenerator.com/privacy
- group: start
  title: ''
  type: Login
  url: https://legalpolicygenerator.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://legalpolicygenerator.com/resources/wordpress-privacy-policy
- group: auth
  href: https://artifacts.apis.io/legalpolicygenerator-com/security/legalpolicygenerator-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/legalpolicygenerator-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/legalpolicygenerator-com/security/legalpolicygenerator-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/legalpolicygenerator-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://legalpolicygenerator.com/
- group: docs
  title: ''
  type: Documentation
  url: https://legalpolicygenerator.com/developers
- group: company
  title: ''
  type: Blog
  url: https://legalpolicygenerator.com/blog
- group: operate
  title: ''
  type: Support
  url: https://legalpolicygenerator.com/contact
coverage:
  checked: '2026-11-15'
  detail: The provider's developer portal lists no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications and only offers a markdown index.
  evidence:
  - status: 200
    url: https://legalpolicygenerator.com/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: Legal Policy Generator provides a free online service to generate privacy policies and terms of service for websites, apps, SaaS and AI products. Operated by Jitoma Solutions s.r.o. in Olomouc, Czech Republic, the platform offers customizable legal documents, supports multiple languages, and includes pricing, resources, and a blog. It aims to simplify compliance for businesses without legal expertise.
image: https://legalpolicygenerator.com/assets/og-default.png?v=ace3bebddc
layout: provider
modified: '2026-11-15'
name: Legal Policy Generator
nav: Providers
network: true
overview: 'Legal Policy Generator is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal Tech, Privacy, Software-as-a-Service, and Documentation.


  Legal Policy Generator''s developer surface includes getting-started guide, documentation, engineering blog, support, and 12 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 19.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.54
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/legalpolicygenerator-com/legalpolicygenerator-com-2026-12-08T224307.png
security:
- kind: domain-security
  name: Legal Policy Generator Domain Security
  slug: legalpolicygenerator-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Legal Policy Generator Vulnerability Disclosure
  slug: legalpolicygenerator-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: legalpolicygenerator-com
tags:
- Company
- Legal Tech
- Privacy
- Software-as-a-Service
- Documentation
website: https://legalpolicygenerator.com/
---
