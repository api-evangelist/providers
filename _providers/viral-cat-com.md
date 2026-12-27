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
  band: agent-aware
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for Viral Cat platform, describing endpoints for platform integration.
  name: Viral Cat API
  slug: viral-cat-api
- description: Viral Cat API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: Viral Cat API
  slug: viral-cat-com-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/viral-cat-com/capabilities/viral-cat-com-capability-edges.yml
  title: Viral Cat Business Capability Map
  type: CapabilityMap
  url: capabilities/viral-cat-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/viral-cat-com/plans/viral-cat-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/viral-cat-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/viral-cat-com/rules/viral-cat-com-rules.yml
  title: ''
  type: Spectral
  url: rules/viral-cat-com-rules.yml
- group: design
  href: https://artifacts.apis.io/viral-cat-com/json-ld/viral-cat-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/viral-cat-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/viral-cat-com/vocabulary/viral-cat-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/viral-cat-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/viral-cat-com/data-model/viral-cat-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/viral-cat-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://viral-cat.com/privacy-policy
- group: design
  href: https://artifacts.apis.io/viral-cat-com/conformance/viral-cat-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/viral-cat-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/viral-cat-com/llms/viral-cat-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/viral-cat-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/viral-cat-com/well-known/viral-cat-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/viral-cat-com-security.txt
- group: agent
  href: https://artifacts.apis.io/viral-cat-com/well-known/viral-cat-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/viral-cat-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/viral-cat-com/hosts/viral-cat-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/viral-cat-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/viral-cat-com/vendors/viral-cat-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/viral-cat-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/viral-cat-com/security/viral-cat-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/viral-cat-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/viral-cat-com/security/viral-cat-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viral-cat-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://viral-cat.com/
- group: docs
  title: ''
  type: Documentation
  url: https://viral-cat.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://viral-cat.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://viral-cat.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://viral-cat.com/signin
- group: start
  title: ''
  type: Login
  url: https://viral-cat.com/signin
- group: operate
  title: ''
  type: Support
  url: https://viral-cat.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://viral-cat.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://viral-cat.com/privacy-policy
created: '2026-11-27'
description: Viral Cat provides a platform for viral marketing automation, enabling creators and brands to launch, track, and optimize social media campaigns across multiple channels. The service offers real‑time analytics, audience segmentation, and AI‑driven content suggestions to maximize engagement. Users can integrate with popular social networks via OAuth, schedule posts, and measure ROI through detailed dashboards. Viral Cat emphasizes data privacy, compliance with GDPR, and offers tiered pricing for individuals, agencies, and enterprises.
image: https://viral-cat.com/opengraph-image
json_schemas:
- name: PatchApiPostsRequest
  property_count: 2
  slug: viral-cat-com-patch-api-posts-request
- name: PostApiPostsRequest
  property_count: 9
  slug: viral-cat-com-post-api-posts-request
- name: PostApiPostsSkipRequest
  property_count: 2
  slug: viral-cat-com-post-api-posts-skip-request
- name: PostApiPostsTiktokStatusResponse
  property_count: 6
  slug: viral-cat-com-post-api-posts-tiktok-status-response
- name: PutApiPostsBundleRequest
  property_count: 4
  slug: viral-cat-com-put-api-posts-bundle-request
- name: PutApiPostsRequest
  property_count: 9
  slug: viral-cat-com-put-api-posts-request
jsonld:
- class_count: 19
  name: Viral Cat Com Context
  property_count: 32
  slug: viral-cat-com-context
layout: provider
modified: '2026-11-27'
name: Viral Cat
nav: Providers
network: true
overview: 'Viral Cat is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Marketing, Automation, Analytics, Social Media, and Artificial Intelligence.


  The Viral Cat catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Viral Cat''s developer surface includes documentation, API reference, pricing, signup flow, support, and 19 more developer resources.'
plans:
- name: Viral Cat Plans Pricing
  plan_count: 3
  slug: viral-cat-com-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Viral Cat API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: viral-cat-com-rules
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 34.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.7
  coverage:
    artifact_dirs: 18
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Viral Cat Domain Security
  slug: viral-cat-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Viral Cat Vulnerability Disclosure
  slug: viral-cat-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: viral-cat-com
tags:
- Marketing
- Automation
- Analytics
- Social Media
- Artificial Intelligence
website: https://viral-cat.com/
---
