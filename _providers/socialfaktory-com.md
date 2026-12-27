---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SocialFaktory API providing video generation and social post creation
  name: SocialFaktory API
  slug: socialfaktory-api
- baseURL: https://www.socialfaktory.com/v1
  baseurl_source: declared
  description: 'SocialFaktory API API: 37 operations.'
  name: SocialFaktory API API
  slug: socialfaktory-api-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/socialfaktory-com/rules/socialfaktory-com-rules.yml
  title: ''
  type: Spectral
  url: rules/socialfaktory-com-rules.yml
- group: design
  href: https://artifacts.apis.io/socialfaktory-com/json-ld/socialfaktory-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/socialfaktory-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/socialfaktory-com/vocabulary/socialfaktory-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/socialfaktory-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/socialfaktory-com/conformance/socialfaktory-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/socialfaktory-com-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/socialfaktory-com/plans/socialfaktory-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/socialfaktory-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/socialfaktory-com/data-model/socialfaktory-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/socialfaktory-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/socialfaktory-com/changelog/socialfaktory-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/socialfaktory-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/socialfaktory-com/conventions/socialfaktory-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/socialfaktory-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/socialfaktory-com/conventions/socialfaktory-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/socialfaktory-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/socialfaktory-com/security/socialfaktory-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/socialfaktory-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/socialfaktory-com/authentication/socialfaktory-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/socialfaktory-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/socialfaktory-com/errors/socialfaktory-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/socialfaktory-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/socialfaktory-com/llms/socialfaktory-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/socialfaktory-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/socialfaktory-com/well-known/socialfaktory-com-socialfaktory-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/socialfaktory-com-socialfaktory-security.txt
- group: auth
  href: https://artifacts.apis.io/socialfaktory-com/well-known/socialfaktory-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/socialfaktory-com-security.txt
- group: agent
  href: https://artifacts.apis.io/socialfaktory-com/well-known/socialfaktory-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/socialfaktory-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/socialfaktory-com/hosts/socialfaktory-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/socialfaktory-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/socialfaktory-com/vendors/socialfaktory-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/socialfaktory-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.socialfaktory.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.socialfaktory.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.socialfaktory.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.socialfaktory.com/plans
- group: start
  title: ''
  type: Login
  url: https://www.socialfaktory.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.socialfaktory.com/docs/mcp
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.socialfaktory.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.socialfaktory.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.socialfaktory.com/blog/can-claude-post-to-linkedin
- group: docs
  title: ''
  type: APIReference
  url: https://www.socialfaktory.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/socialfaktory-com/security/socialfaktory-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/socialfaktory-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/socialfaktory-com/security/socialfaktory-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/socialfaktory-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://socialfaktory.com/
created: '2026-11-24'
description: SocialFaktory provides AI‑generated social media content, creating videos with AI actors and real voices, as well as LinkedIn and X posts and images. Users can input a brief and receive ready‑to‑post multimedia across up to eight channels, streamlining content creation for brands and creators.
image: https://www.socialfaktory.com/og/en/landing.jpg
jsonld:
- class_count: 1
  name: Socialfaktory Com Context
  property_count: 3
  slug: socialfaktory-com-context
layout: provider
modified: '2026-11-24'
name: SocialFaktory
nav: Providers
network: true
overview: 'SocialFaktory publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Artificial Intelligence, Social Media, Content Generation, Video, and Marketing.


  The SocialFaktory catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SocialFaktory''s developer surface includes changelog, authentication, pricing, documentation, engineering blog, getting-started guide, API reference, and 24 more developer resources.'
plans:
- name: SocialFaktory Plans Pricing
  plan_count: 6
  slug: socialfaktory-com-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: SocialFaktory API Rules
  rule_count: 46
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 3
  slug: socialfaktory-com-rules
score:
  band: developing
  composite: 47.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.49
  coverage:
    artifact_dirs: 21
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 36.5
    developer_ergonomics: 41.9
    discoverability: 83.9
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.5
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SocialFaktory Authentication
  slug: socialfaktory-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SocialFaktory Domain Security
  slug: socialfaktory-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SocialFaktory Vulnerability Disclosure
  slug: socialfaktory-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: socialfaktory-com
tags:
- Artificial Intelligence
- Social Media
- Content Generation
- Video
- Marketing
website: https://socialfaktory.com/
---
