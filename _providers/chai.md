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
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/chai/llms/chai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chai-llms.txt
- group: agent
  href: https://artifacts.apis.io/chai/well-known/chai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chai-well-known.yml
- group: other
  href: https://artifacts.apis.io/chai/hosts/chai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chai-hosts.yml
- group: other
  href: https://artifacts.apis.io/chai/vendors/chai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chai-vendors.yml
- group: build
  href: https://artifacts.apis.io/chai/packages/chai-packages.yml
  title: ''
  type: SDKs
  url: packages/chai-packages.yml
- group: build
  href: https://artifacts.apis.io/chai/packages/chai-packages.yml
  title: ''
  type: Packages
  url: packages/chai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chai.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chai.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://chai.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/chai/security/chai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chai.com/
- group: commercial
  href: https://artifacts.apis.io/chai/terms/chai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chai/privacy/chai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chai/eligibility/chai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chai/ai-preferences/chai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chai-ai-preferences.yml
coverage:
  checked: '2026-10-08'
  detail: GraphQL endpoint requires authentication and returns only partial schema.
  evidence:
  - status: 200
    url: https://chai.com/api/graphql
  reason: partner-login
  state: gated
created: '2026-10-07'
description: Chai AI provides a platform for creating and deploying AI-powered characters and chatbots. Users can build, customize, and integrate conversational agents across apps, games, and services. The service offers a library of pre-built characters, tools for training, and APIs for real-time interaction, targeting developers and creators looking to add rich, interactive AI experiences.
image: http://chai.com/cdn/shop/files/RELEASE_Chai.com_Logo_Primary_ChaiMadeEasy-01_1200px.png?crop=center&height=1200&v=1636136059&width=1200
layout: provider
modified: '2026-10-07'
name: Chai
nav: Providers
network: true
overview: Chai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Platform, Chatbots, and Conversational AI.
random_paper: 5
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    base: 13.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.89
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 11.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chai/chai-2026-11-03T123756.png
security:
- kind: domain-security
  name: Chai Domain Security
  slug: chai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: chai
tags:
- Company
- Artificial Intelligence
- Platform
- Chatbots
- Conversational AI
website: https://chai.com/
---
