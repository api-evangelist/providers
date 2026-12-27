---
access_model:
  confidence: low
  label: Freemium · Requires approval
  onboarding: approval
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
    operation_distinctiveness: distinct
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Partner operations API as documented
  name: SoundGTM API
  slug: soundgtm-api
- description: 'SoundGTM API as documented publicly: 18 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: SoundGTM API
  slug: soundgtm-com-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/soundgtm-com/capabilities/soundgtm-com-capability-edges.yml
  title: SoundGTM Business Capability Map
  type: CapabilityMap
  url: capabilities/soundgtm-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/soundgtm-com/plans/soundgtm-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/soundgtm-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/soundgtm-com/rules/soundgtm-com-rules.yml
  title: ''
  type: Spectral
  url: rules/soundgtm-com-rules.yml
- group: design
  href: https://artifacts.apis.io/soundgtm-com/json-ld/soundgtm-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/soundgtm-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/soundgtm-com/vocabulary/soundgtm-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/soundgtm-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/soundgtm-com/data-model/soundgtm-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/soundgtm-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/soundgtm-com/conformance/soundgtm-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/soundgtm-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/soundgtm-com/llms/soundgtm-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/soundgtm-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/soundgtm-com/well-known/soundgtm-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/soundgtm-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/soundgtm-com/hosts/soundgtm-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/soundgtm-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/soundgtm-com/vendors/soundgtm-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/soundgtm-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://partnertracker.soundgtm.com/auth/login
- group: company
  title: ''
  type: Blog
  url: https://soundgtm.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.soundgtm.com/getting-started
- group: auth
  href: https://artifacts.apis.io/soundgtm-com/security/soundgtm-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soundgtm-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://soundgtm.com/
- group: docs
  title: ''
  type: Documentation
  url: https://soundgtm.com/product
- group: commercial
  title: ''
  type: Pricing
  url: https://soundgtm.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://soundgtm.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://soundgtm.com/terms-conditions
coverage:
  checked: '2026-11-25'
  detail: Documentation pages are rendered via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://partnertracker.soundgtm.com/docs/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-25'
description: SoundGTM provides partner operations platform for founders, enabling tracking, payouts, and automation of partnership programs. It integrates with CRM and Stripe, offering dashboards, deal tracking, and commission calculations to streamline B2B referral partnerships. The service aims to replace spreadsheets and manual processes, delivering a SaaS solution for partner program management.
image: https://soundgtm.com/og-default.png
json_schemas:
- name: PostApiV1AnnouncementsRequest
  property_count: 4
  slug: soundgtm-com-post-api-v1-announcements-request
- name: PostApiV1CommissionsPaymentidPaidRequest
  property_count: 1
  slug: soundgtm-com-post-api-v1-commissions-paymentid-paid-request
- name: PostApiV1DealsDealidPartnerRequest
  property_count: 3
  slug: soundgtm-com-post-api-v1-deals-dealid-partner-request
- name: PostApiV1DealsDealidStageRequest
  property_count: 1
  slug: soundgtm-com-post-api-v1-deals-dealid-stage-request
- name: PostApiV1PartnersPartneridEmailDraftRequest
  property_count: 3
  slug: soundgtm-com-post-api-v1-partners-partnerid-email-draft-request
- name: PutApiV1IdealPartnerProfileRequest
  property_count: 2
  slug: soundgtm-com-put-api-v1-ideal-partner-profile-request
jsonld:
- class_count: 12
  name: Soundgtm Com Context
  property_count: 16
  slug: soundgtm-com-context
layout: provider
modified: '2026-11-25'
name: SoundGTM
nav: Providers
network: true
overview: 'SoundGTM is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Software-as-a-Service, Partnerships, B2B, Referrals, and Automation.


  The SoundGTM catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SoundGTM''s developer surface includes engineering blog, getting-started guide, documentation, pricing, and 16 more developer resources.'
plans:
- name: SoundGTM Plans Pricing
  plan_count: 5
  slug: soundgtm-com-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: SoundGTM API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: soundgtm-com-rules
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 32.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.79
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.8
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
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SoundGTM Domain Security
  slug: soundgtm-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: soundgtm-com
tags:
- Software-as-a-Service
- Partnerships
- B2B
- Referrals
- Automation
website: https://soundgtm.com/
---
