---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: InfluTo affiliate platform API documented at the developer reference.
  name: InfluTo API
  slug: influto-api
- baseURL: https://influ.to
  baseurl_source: declared
  description: 'InfluTo API as documented publicly: 20 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: InfluTo API
  slug: influ-to-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/influ-to/plans/influ-to-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/influ-to-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/influ-to/rules/influ-to-rules.yml
  title: ''
  type: Spectral
  url: rules/influ-to-rules.yml
- group: design
  href: https://artifacts.apis.io/influ-to/json-ld/influ-to-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/influ-to-context.jsonld
- group: design
  href: https://artifacts.apis.io/influ-to/vocabulary/influ-to-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/influ-to-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/influ-to/data-model/influ-to-data-model.yml
  title: ''
  type: DataModel
  url: data-model/influ-to-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://influ.to/security
- group: design
  href: https://artifacts.apis.io/influ-to/conformance/influ-to-conformance.yml
  title: ''
  type: Conformance
  url: conformance/influ-to-conformance.yml
- group: agent
  href: https://artifacts.apis.io/influ-to/llms/influ-to-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/influ-to-llms.txt
- group: agent
  href: https://artifacts.apis.io/influ-to/well-known/influ-to-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/influ-to-well-known.yml
- group: other
  href: https://artifacts.apis.io/influ-to/hosts/influ-to-hosts.yml
  title: ''
  type: Hosts
  url: hosts/influ-to-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://influ.to/terms
- group: operate
  title: ''
  type: Support
  url: https://influ.to/help
- group: auth
  title: ''
  type: Security
  url: https://influ.to/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://influ.to/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/influto
- group: company
  title: ''
  type: Blog
  url: https://influ.to/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://influ.to/pricing
- group: start
  title: ''
  type: SignUp
  url: https://influ.to/auth/signup?type=developer
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.influ.to/quick-start
- group: docs
  title: ''
  type: Documentation
  url: https://docs.influ.to/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.influ.to/agents/tools.md
- group: auth
  href: https://artifacts.apis.io/influ-to/security/influ-to-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/influ-to-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/influ-to/security/influ-to-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/influ-to-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/influ-to/security/influ-to-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/influ-to-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://influ.to/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/influto/influto-plugin
coverage:
  checked: '2026-11-12'
  detail: Docs are served as a JavaScript SPA, no machine‑readable spec could be extracted.
  evidence:
  - status: 200
    url: https://docs.influ.to
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: InfluTo provides an affiliate program platform for mobile app developers on iOS and Android. Creators can share referral links or codes, and InfluTo tracks subscriptions, verifies purchases, and pays recurring commissions. The service is free to start with a 10% commission on earned revenue, offering tools for attribution, reporting, and payout management.
image: https://influ.to/og-developer.png
json_schemas:
- name: GetSdkAttributionResponse
  property_count: 6
  slug: influ-to-get-sdk-attribution-response
- name: PostSdkEventRequest
  property_count: 5
  slug: influ-to-post-sdk-event-request
- name: PostSdkInitRequest
  property_count: 17
  slug: influ-to-post-sdk-init-request
- name: PostSdkPurchaseRequest
  property_count: 8
  slug: influ-to-post-sdk-purchase-request
- name: PostSdkPurchaseResponse
  property_count: 7
  slug: influ-to-post-sdk-purchase-response
- name: PostSdkSetReferralCodeResponse
  property_count: 8
  slug: influ-to-post-sdk-set-referral-code-response
jsonld:
- class_count: 14
  name: Influ To Context
  property_count: 58
  slug: influ-to-context
layout: provider
modified: '2026-11-12'
name: InfluTo
nav: Providers
network: true
overview: 'InfluTo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Affiliates, Mobile, iOS, Android, and Marketing.


  The InfluTo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  InfluTo''s developer surface includes support, engineering blog, pricing, signup flow, getting-started guide, documentation, API reference, and 19 more developer resources.'
plans:
- name: InfluTo Plans Pricing
  plan_count: 1
  slug: influ-to-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: InfluTo API Rules
  rule_count: 43
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 1
  slug: influ-to-rules
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    base: 39.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.49
  coverage:
    artifact_dirs: 20
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 41.2
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/influ-to/influ-to-2026-12-08T220459.png
security:
- kind: domain-security
  name: InfluTo Domain Security
  slug: influ-to-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: InfluTo Vulnerability Disclosure
  slug: influ-to-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: InfluTo Trust Center
  slug: influ-to-trust-center
  summary_line: PCI DSS, GDPR
slug: influ-to
tags:
- Affiliates
- Mobile
- iOS
- Android
- Marketing
website: https://influ.to/
---
