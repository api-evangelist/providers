---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
    error_semantics: derived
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
  score: 15.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for ManyMeet platform providing webinar and marketing automation features.
  name: ManyMeet API
  slug: manymeet-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/getmanymeet-com/rules/getmanymeet-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getmanymeet-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getmanymeet-com/json-ld/getmanymeet-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getmanymeet-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getmanymeet-com/vocabulary/getmanymeet-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getmanymeet-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getmanymeet-com/conformance/getmanymeet-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getmanymeet-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/getmanymeet-com/data-model/getmanymeet-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getmanymeet-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/getmanymeet-com/authentication/getmanymeet-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getmanymeet-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/getmanymeet-com/errors/getmanymeet-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getmanymeet-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/getmanymeet-com/llms/getmanymeet-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getmanymeet-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/getmanymeet-com/well-known/getmanymeet-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getmanymeet-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getmanymeet-com/hosts/getmanymeet-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getmanymeet-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getmanymeet-com/vendors/getmanymeet-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getmanymeet-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.getmanymeet.com/auth/login
- group: auth
  href: https://artifacts.apis.io/getmanymeet-com/security/getmanymeet-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getmanymeet-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getmanymeet.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://getmanymeet.com/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getmanymeet.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getmanymeet.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://getmanymeet.com/support/
- group: company
  title: ''
  type: Blog
  url: https://getmanymeet.com/journal/
created: '2026-11-09'
description: ManyMeet provides a platform to run personal sales webinars on Zoom Meetings, integrating with Brevo to track attendee behavior, engagement, and trigger follow‑up actions. The service helps businesses turn Zoom meetings into real webinars, capturing signals such as watch time and engagement, and automating marketing workflows via Brevo. It aims to enhance sales outreach by combining webinar hosting with marketing automation.
image: https://storage.googleapis.com/bmlpublic/manymeet/images/manymeet-banner-1200x630.webp
jsonld:
- class_count: 12
  name: Getmanymeet Com Context
  property_count: 30
  slug: getmanymeet-com-context
layout: provider
modified: '2026-11-09'
name: ManyMeet
nav: Providers
network: true
overview: 'ManyMeet publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Webinar, Sales, Marketing Automation, Zoom Integration, and Many Meet.


  The ManyMeet catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ManyMeet''s developer surface includes authentication, pricing, support, engineering blog, and 15 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: ManyMeet API Rules
  rule_count: 37
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 5
  slug: getmanymeet-com-rules
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.6
  coverage:
    artifact_dirs: 20
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 17.5
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.6
  provenance:
    conformance: derived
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/getmanymeet-com/getmanymeet-com-2026-12-08T212123.png
security:
- kind: authentication
  name: ManyMeet Authentication
  slug: getmanymeet-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ManyMeet Domain Security
  slug: getmanymeet-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getmanymeet-com
tags:
- Webinar
- Sales
- Marketing Automation
- Zoom Integration
- Many Meet
website: https://getmanymeet.com/
---
