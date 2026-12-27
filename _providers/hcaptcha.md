---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: hCaptcha Agentic Access
  operation_count: 1
  slug: hcaptcha-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: The /siteverify endpoint validates an hCaptcha response token submitted by a browser. The server POSTs the token, secret key, and optional remote IP, and receives a JSON response indicating success, h
  name: hCaptcha Siteverify API
  slug: siteverify
- description: The hCaptcha JS widget renders the visible or invisible challenge on a page and produces a response token on success. Developers include a script tag pointing at js.hcaptcha.com/1/api.js and place a d
  name: hCaptcha JavaScript Widget
  slug: js-widget
- description: Invisible hCaptcha runs the challenge in the background and only surfaces a visible puzzle when risk requires it. It is configured via the same widget script and an additional data-size="invisible" at
  name: hCaptcha Invisible
  slug: invisible
- description: 'hCaptcha publishes native iOS and Android SDKs (with React Native and Flutter wrappers) so mobile apps can present the same risk-based challenges as the web widget and obtain response tokens that the '
  name: hCaptcha Mobile SDKs
  slug: mobile-sdks
- description: hCaptcha Enterprise extends the core challenge with advanced bot detection, account defense (ATO and fake-account protection), MFA and pull-based SMS, fraud signals, and management APIs for provisioni
  name: hCaptcha Enterprise
  slug: enterprise
- baseURL: https://api.hcaptcha.com
  baseurl_source: declared
  description: The Siteverify API from hCaptcha — 1 operation(s) for siteverify.
  name: hCaptcha Siteverify API
  phrasing_intents:
  - id: siteverify
    intent: Verify a hCaptcha response token
    question: How do I check that a user passed the hCaptcha challenge?
  phrasing_ops: 1
  slug: hcaptcha-siteverify-api
artifact_total: 18
collections:
- collection_type: open
  name: hCaptcha Siteverify API
  slug: open-hcaptcha-siteverify-api
- collection_type: open
  name: hCaptcha API
  slug: open-hcaptcha
common:
- group: start
  title: ''
  type: Login
  url: https://dashboard.hcaptcha.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.hcaptcha.com/blog
- group: design
  href: https://artifacts.apis.io/hcaptcha/rules/hcaptcha-rules.yml
  title: ''
  type: Spectral
  url: rules/hcaptcha-rules.yml
- group: design
  href: https://artifacts.apis.io/hcaptcha/json-ld/hcaptcha-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hcaptcha-context.jsonld
- group: design
  href: https://artifacts.apis.io/hcaptcha/vocabulary/hcaptcha-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hcaptcha-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hcaptcha/data-model/hcaptcha-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hcaptcha-data-model.yml
- group: design
  href: https://artifacts.apis.io/hcaptcha/conformance/hcaptcha-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hcaptcha-conformance.yml
- group: other
  href: https://artifacts.apis.io/hcaptcha/overlays/hcaptcha-siteverify-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hcaptcha-siteverify-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/hcaptcha/llms/hcaptcha-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hcaptcha-llms.txt
- group: other
  href: https://artifacts.apis.io/hcaptcha/hosts/hcaptcha-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hcaptcha-hosts.yml
- group: build
  href: https://artifacts.apis.io/hcaptcha/integrations/hcaptcha-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hcaptcha-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hcaptcha/vendors/hcaptcha-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hcaptcha-vendors.yml
- group: build
  href: https://artifacts.apis.io/hcaptcha/packages/hcaptcha-packages.yml
  title: ''
  type: SDKs
  url: packages/hcaptcha-packages.yml
- group: build
  href: https://artifacts.apis.io/hcaptcha/packages/hcaptcha-packages.yml
  title: ''
  type: Packages
  url: packages/hcaptcha-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hcaptcha.com/terms
- group: commercial
  href: https://artifacts.apis.io/hcaptcha/plans/hcaptcha-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hcaptcha-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hcaptcha/rate-limits/hcaptcha-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hcaptcha-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hcaptcha/finops/hcaptcha-finops.yml
  title: ''
  type: FinOps
  url: finops/hcaptcha-finops.yml
- group: other
  href: https://artifacts.apis.io/hcaptcha/capabilities/hcaptcha-capability-edges.yml
  title: hCaptcha Business Capability Map
  type: CapabilityMap
  url: capabilities/hcaptcha-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hcaptcha/agentic-access/hcaptcha-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hcaptcha-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hcaptcha/security/hcaptcha-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hcaptcha-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hcaptcha/authentication/hcaptcha-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hcaptcha-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.hcaptcha.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hcaptcha.com/
- group: other
  title: ''
  type: Enterprise
  url: https://www.hcaptcha.com/enterprise
- group: start
  title: ''
  type: Signup
  url: https://www.hcaptcha.com/signup-interstitial
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hcaptcha.com/#pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hCaptcha
- group: commercial
  title: ''
  type: Privacy
  url: https://www.hcaptcha.com/privacy
- group: operate
  title: ''
  type: Status
  url: https://status.hcaptcha.com/
- group: other
  href: https://artifacts.apis.io/hcaptcha/privacy/hcaptcha-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hcaptcha-privacy-policy.yml
coverage:
  checked: '2026-12-09'
  detail: Documentation pages are rendered via Docusaurus JavaScript and provide no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://docs.hcaptcha.com/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-23'
description: hCaptcha, operated by Intuition Machines, is a privacy-focused CAPTCHA and bot-defense platform used as a drop-in replacement for Google reCAPTCHA. The free Publisher and Pro tiers offer a JavaScript widget and a server-side /siteverify endpoint that issue and verify single-use tokens. The Enterprise tier (hCaptcha Enterprise) adds advanced bot detection, account defense, MFA, machine-learning fraud signals, and management APIs. hCaptcha is broadly integrated into web frameworks and CMS platforms (React, Vue, Angular, Node/Express, WordPress, Magento) and ships first-party mobile SDKs for iOS and Android.
finops:
- has_sources: false
  method: generated
  name: hCaptcha Finops
  primary_unit: ''
  service_category: API
  slug: hcaptcha-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hcaptcha.png
json_schemas:
- name: SiteverifyResponse
  property_count: 7
  slug: hcaptcha-siteverify-response
jsonld:
- class_count: 1
  name: Hcaptcha Context
  property_count: 7
  slug: hcaptcha-context
layout: provider
modified: '2026-05-23'
name: hCaptcha
nav: Providers
network: true
overview: 'hCaptcha publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Siteverify API, and 5 more. Tagged areas include CAPTCHA, Bot Defense, Privacy, hCaptcha, and Intuition Machines.


  The hCaptcha catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  hCaptcha''s developer surface includes engineering blog, authentication, documentation, signup flow, pricing, privacy policy, status page, and 24 more developer resources.'
plans:
- name: hCaptcha Plans Pricing
  plan_count: 1
  slug: hcaptcha-plans-pricing
- name: hCaptcha Pricing
  plan_count: 2
  slug: hcaptcha-pricing
random_paper: 28
rate_limits:
- limit_count: 2
  name: hCaptcha Rate Limits
  slug: hcaptcha-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: hCaptcha API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: hcaptcha-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 15.1
      score: 23.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.3
  coverage:
    artifact_dirs: 31
    catalog_earned: 57.2
    catalog_earned_first_party: 0.0
    catalog_gap: 57.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 61.0
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 41.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hcaptcha/hcaptcha-2026-06-20T182548.png
security:
- kind: authentication
  name: hCaptcha Authentication
  slug: hcaptcha-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: hCaptcha Domain Security
  slug: hcaptcha-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hcaptcha
tags:
- CAPTCHA
- Bot Defense
- Privacy
- hCaptcha
- Intuition Machines
- Account Defense
- Enterprise Security
website: https://www.hcaptcha.com/
---
