---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://abcdefgh.supabase.co
  baseurl_source: declared
  description: VibeFix API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: VibeFix API
  slug: vibe-fixer-com-api
artifact_total: 12
common:
- group: operate
  href: https://artifacts.apis.io/vibe-fixer-com/rate-limits/vibe-fixer-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vibe-fixer-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vibe-fixer-com/plans/vibe-fixer-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vibe-fixer-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vibe-fixer-com/rules/vibe-fixer-com-rules.yml
  title: ''
  type: Spectral
  url: rules/vibe-fixer-com-rules.yml
- group: design
  href: https://artifacts.apis.io/vibe-fixer-com/json-ld/vibe-fixer-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vibe-fixer-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/vibe-fixer-com/vocabulary/vibe-fixer-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vibe-fixer-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vibe-fixer-com/data-model/vibe-fixer-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vibe-fixer-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/vibe-fixer-com/security/vibe-fixer-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/vibe-fixer-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/vibe-fixer-com/conformance/vibe-fixer-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vibe-fixer-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vibe-fixer-com/llms/vibe-fixer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vibe-fixer-com-llms.txt
- group: other
  href: https://artifacts.apis.io/vibe-fixer-com/a2a/vibe-fixer-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vibe-fixer-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/vibe-fixer-com/well-known/vibe-fixer-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vibe-fixer-com-security.txt
- group: agent
  href: https://artifacts.apis.io/vibe-fixer-com/well-known/vibe-fixer-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vibe-fixer-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/vibe-fixer-com/hosts/vibe-fixer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vibe-fixer-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vibe-fixer.com/terms
- group: operate
  title: ''
  type: Support
  url: https://vibe-fixer.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vibe-fixer.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vibe-fixer
- group: docs
  title: ''
  type: Documentation
  url: https://vibe-fixer.com/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://vibe-fixer.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://vibe-fixer.com/guides/firebase-app-not-authorized-to-use-firebase-authentication
- group: auth
  href: https://artifacts.apis.io/vibe-fixer-com/security/vibe-fixer-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vibe-fixer-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vibe-fixer-com/security/vibe-fixer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vibe-fixer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vibe-fixer.com/
coverage:
  checked: '2026-11-28'
  detail: The provider's documentation pages (e.g., https://vibe-fixer.com/guides) are publicly readable but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is published.
  evidence:
  - status: 200
    url: https://vibe-fixer.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: VibeFix (vibe-fixer.com) is an AI‑driven service that automatically diagnoses and repairs broken functionality in live applications, including Shopify stores and Supabase integrations. Users can submit a broken app, receive a detailed analysis of the failure, and get code fixes that are applied and re‑tested on the live site. The platform offers a free initial check and paid plans for ongoing monitoring and deeper fixes, positioning itself as a developer‑friendly tool for rapid error resolution.
image: https://vibe-fixer.com/brand-mark.png
json_schemas:
- name: GetRestV1TodosResponse
  property_count: 2
  slug: vibe-fixer-com-get-rest-v1-todos-response
- name: PatchAdminV2ProjectsProjectidConfigRequest
  property_count: 1
  slug: vibe-fixer-com-patch-admin-v2-projects-projectid-config-request
- name: PatchV1ProjectsProjectRefConfigAuthRequest
  property_count: 6
  slug: vibe-fixer-com-patch-v1-projects-project-ref-config-auth-request
- name: PostV1CheckoutSessionsRequest
  property_count: 6
  slug: vibe-fixer-com-post-v1-checkout-sessions-request
- name: PostV1CheckoutSessionsResponse
  property_count: 2
  slug: vibe-fixer-com-post-v1-checkout-sessions-response
jsonld:
- class_count: 5
  name: Vibe Fixer Com Context
  property_count: 15
  slug: vibe-fixer-com-context
layout: provider
modified: '2026-11-28'
name: VibeFix
nav: Providers
network: true
overview: 'VibeFix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Developer Tools, Error Fixing, and Shopify.


  The VibeFix catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  VibeFix''s developer surface includes support, documentation, pricing, getting-started guide, and 19 more developer resources.'
plans:
- name: VibeFix Plans Pricing
  plan_count: 4
  slug: vibe-fixer-com-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 2
  name: VibeFix Rate Limits
  slug: vibe-fixer-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: VibeFix API Rules
  rule_count: 45
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 3
  slug: vibe-fixer-com-rules
score:
  band: developing
  composite: 39.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 37.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.78
  coverage:
    artifact_dirs: 20
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.1
    developer_ergonomics: 25.6
    discoverability: 83.9
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.8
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
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VibeFix Domain Security
  slug: vibe-fixer-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: VibeFix Vulnerability Disclosure
  slug: vibe-fixer-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vibe-fixer-com
tags:
- Company
- Artificial Intelligence
- Developer Tools
- Error Fixing
- Shopify
website: https://vibe-fixer.com/
---
