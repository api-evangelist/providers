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
  href: https://artifacts.apis.io/fairplayai/llms/fairplayai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fairplayai-llms.txt
- group: other
  href: https://artifacts.apis.io/fairplayai/hosts/fairplayai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fairplayai-hosts.yml
- group: other
  href: https://artifacts.apis.io/fairplayai/vendors/fairplayai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fairplayai-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://fairplay.ai/news/
- group: other
  title: ''
  type: Leadership
  url: https://fairplay.ai/team/
- group: auth
  href: https://artifacts.apis.io/fairplayai/security/fairplayai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fairplayai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fairplay.ai
- group: docs
  title: ''
  type: Documentation
  url: https://fairplay.ai/resources
- group: company
  title: ''
  type: Blog
  url: https://fairplay.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fairplay.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fairplay.ai/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://fairplay.ai/contact-us
coverage:
  checked: '2026-12-01'
  detail: Documentation lists product pages but provides no public OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://fairplay.ai/resources
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: FairPlay is an AI enablement platform for financial services and insurance, offering testing, tuning, validation, and compliance solutions for AI models and agents. The company provides resources such as model risk management manuals, AI exam readiness handbooks, and a suite of tools to accelerate safe AI deployment in the finance sector.
image: https://fairplay.ai/wp-content/uploads/2024/05/og-fairplay-img-2.webp
layout: provider
modified: '2026-12-01'
name: Fairplayai
nav: Providers
network: true
overview: 'Fairplayai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Financial Services, Compliance, Model Validation, and Insurance.


  Fairplayai''s developer surface includes documentation, engineering blog, and 10 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 16.6
      score: 8.1
      weight: 0.15
    base: 11.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.34
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 10.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fairplayai Domain Security
  slug: fairplayai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fairplayai
tags:
- Artificial Intelligence
- Financial Services
- Compliance
- Model Validation
- Insurance
website: https://fairplay.ai
---
