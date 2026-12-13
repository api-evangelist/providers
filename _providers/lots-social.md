---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    agent_skills: documented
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-12'
api_count: 2
apis:
- description: API for LotsSocial platform, documented at the developer portal.
  name: LotsSocial API
  slug: lotssocial-api
- description: 'LotsSocial API as documented publicly: 45 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: LotsSocial API
  slug: lots-social-api
artifact_total: 15
common:
- group: auth
  href: https://artifacts.apis.io/lots-social/well-known/lots-social-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lots-social-www-security.txt
- group: commercial
  href: https://artifacts.apis.io/lots-social/plans/lots-social-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lots-social-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lots-social/rules/lots-social-rules.yml
  title: ''
  type: Spectral
  url: rules/lots-social-rules.yml
- group: design
  href: https://artifacts.apis.io/lots-social/json-ld/lots-social-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lots-social-context.jsonld
- group: design
  href: https://artifacts.apis.io/lots-social/vocabulary/lots-social-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lots-social-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lots-social/data-model/lots-social-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lots-social-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.lotstech.com/security
- group: auth
  href: https://artifacts.apis.io/lots-social/authentication/lots-social-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lots-social-authentication.yml
- group: design
  href: https://artifacts.apis.io/lots-social/conformance/lots-social-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lots-social-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lots-social/llms/lots-social-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lots-social-llms.txt
- group: auth
  href: https://artifacts.apis.io/lots-social/well-known/lots-social-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lots-social-support-security.txt
- group: auth
  href: https://artifacts.apis.io/lots-social/well-known/lots-social-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lots-social-security.txt
- group: agent
  href: https://artifacts.apis.io/lots-social/well-known/lots-social-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lots-social-well-known.yml
- group: other
  href: https://artifacts.apis.io/lots-social/hosts/lots-social-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lots-social-hosts.yml
- group: other
  href: https://artifacts.apis.io/lots-social/vendors/lots-social-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lots-social-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lots.social/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://lots.social/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lots.social/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://api.lots.social/login
- group: docs
  title: ''
  type: Documentation
  url: https://api.lots.social/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.lots.social/changelog
- group: company
  title: ''
  type: Blog
  url: https://blog.lots.social
- group: commercial
  title: ''
  type: Pricing
  url: https://lots.social/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://lots.social/agents
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.lots.social`
- group: auth
  href: https://artifacts.apis.io/lots-social/security/lots-social-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lots-social-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lots-social/security/lots-social-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lots-social-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lots.social/
coverage:
  checked: '2026-11-17'
  detail: Developer portal pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://lots.social/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: LotsSocial is a social media scheduling platform that integrates with AI agents such as ChatGPT, Claude, Muse, and others. It connects users' social accounts across eleven networks, allowing AI-driven scheduling, publishing, and performance tracking. The service offers a free tier with 5,000 credits, no credit card required, and provides a dashboard with calendar, media library, and analytics. It is part of LotsTech AI Solutions Private Limited.
image: https://lots.social/og-social-agent-2026-10-v2.jpg
json_schemas:
- name: GetApiV1LotssocialAccountsAccountidResponse
  property_count: 4
  slug: lots-social-get-api-v1-lotssocial-accounts-accountid-response
- name: GetApiV1LotssocialConnectLinksResponse
  property_count: 5
  slug: lots-social-get-api-v1-lotssocial-connect-links-response
- name: PostApiV1LotssocialConnectLinkRequest
  property_count: 7
  slug: lots-social-post-api-v1-lotssocial-connect-link-request
- name: PostApiV1LotssocialMediaMetadataRequest
  property_count: 5
  slug: lots-social-post-api-v1-lotssocial-media-metadata-request
- name: PostApiV1LotssocialMediaRequest
  property_count: 4
  slug: lots-social-post-api-v1-lotssocial-media-request
- name: PostApiV1LotssocialWorkspacesWorkspaceidTransferRequest
  property_count: 3
  slug: lots-social-post-api-v1-lotssocial-workspaces-workspaceid-transfer-request
jsonld:
- class_count: 30
  name: Lots Social Context
  property_count: 49
  slug: lots-social-context
layout: provider
modified: '2026-11-17'
name: LotsSocial
nav: Providers
network: true
overview: 'LotsSocial is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media Scheduler and AI Integration.


  The LotsSocial catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LotsSocial''s developer surface includes authentication, support, documentation, changelog, engineering blog, pricing, getting-started guide, and 21 more developer resources.'
plans:
- name: LotsSocial Plans Pricing
  plan_count: 3
  slug: lots-social-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: LotsSocial API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: lots-social-rules
score:
  band: developing
  composite: 43.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    base: 40.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.04
  coverage:
    artifact_dirs: 21
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -1.2
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 44.2
    discoverability: 66.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.2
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
    score: 30.4
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lots-social/lots-social-2026-12-08T225349.png
security:
- kind: authentication
  name: LotsSocial Authentication
  slug: lots-social-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: LotsSocial Domain Security
  slug: lots-social-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LotsSocial Vulnerability Disclosure
  slug: lots-social-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: lots-social-skill
  slug: lots-social-skill
slug: lots-social
tags:
- Social Media Scheduler
- AI Integration
website: https://lots.social/
---
