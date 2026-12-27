---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://captchas.online
  baseurl_source: declared
  description: Captchas Online API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: Captchas Online API
  slug: captchas-online-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/captchas-online/plans/captchas-online-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/captchas-online-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/captchas-online/rules/captchas-online-rules.yml
  title: ''
  type: Spectral
  url: rules/captchas-online-rules.yml
- group: design
  href: https://artifacts.apis.io/captchas-online/json-ld/captchas-online-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/captchas-online-context.jsonld
- group: design
  href: https://artifacts.apis.io/captchas-online/vocabulary/captchas-online-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/captchas-online-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/captchas-online/data-model/captchas-online-data-model.yml
  title: ''
  type: DataModel
  url: data-model/captchas-online-data-model.yml
- group: design
  href: https://artifacts.apis.io/captchas-online/conformance/captchas-online-conformance.yml
  title: ''
  type: Conformance
  url: conformance/captchas-online-conformance.yml
- group: other
  href: https://artifacts.apis.io/captchas-online/hosts/captchas-online-hosts.yml
  title: ''
  type: Hosts
  url: hosts/captchas-online-hosts.yml
- group: build
  href: https://artifacts.apis.io/captchas-online/packages/captchas-online-packages.yml
  title: ''
  type: SDKs
  url: packages/captchas-online-packages.yml
- group: build
  href: https://artifacts.apis.io/captchas-online/packages/captchas-online-packages.yml
  title: ''
  type: Packages
  url: packages/captchas-online-packages.yml
- group: auth
  href: https://artifacts.apis.io/captchas-online/security/captchas-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/captchas-online-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://captchas.online
- group: docs
  title: ''
  type: Documentation
  url: https://captchas.online/document/
- group: commercial
  title: ''
  type: Pricing
  url: https://captchas.online/pricing.html
- group: start
  title: ''
  type: SignUp
  url: https://captchas.online/register.html
- group: start
  title: ''
  type: Login
  url: https://captchas.online/login.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://captchas.online/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://captchas.online/terms.html
- group: start
  title: ''
  type: Console
  url: https://captchas.online/console/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://captchas.online
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: 'Captchas.Online is a developer CAPTCHA-solving platform offering an HTTP API modeled on the in.php / res.php pattern: clients submit a CAPTCHA (normal images, Google reCAPTCHA v2, v3 and Enterprise, Cloudflare Turnstile and Challenge, Geetest, CaptchaFox, Lemin) to /in.php with an API key and poll /res.php for the answer or token. Plain-text or JSON responses, optional proxy parameters, and thread-based monthly subscription plans, plus browser extensions and software integrations.'
json_schemas:
- name: GetInPhpResponse
  property_count: 2
  slug: captchas-online-get-in-php-response
- name: GetResPhpResponse
  property_count: 2
  slug: captchas-online-get-res-php-response
jsonld:
- class_count: 2
  name: Captchas Online Context
  property_count: 2
  slug: captchas-online-context
layout: provider
modified: '2026-12-16'
name: Captchas.Online
nav: Providers
network: true
overview: 'Captchas.Online is listed with 1 API on the [APIs.io](https://apis.io/) network: Captchas Online API. Tagged areas include Company, CAPTCHA, CAPTCHA Solving, reCAPTCHA, and Cloudflare Turnstile.


  The Captchas.Online catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Captchas.Online''s developer surface includes documentation, pricing, signup flow, developer console, and 14 more developer resources.'
plans:
- name: Captchas.Online Plans Pricing
  plan_count: 4
  slug: captchas-online-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Captchas.Online Rate Limits
  slug: captchas-online-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Captchas.Online API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: captchas-online-rules
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 31.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.29
  coverage:
    artifact_dirs: 17
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 22.6
    developer_ergonomics: 23.3
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.3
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
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Captchas.Online Domain Security
  slug: captchas-online-domain-security
  summary_line: TLSv1.3 · DMARC
slug: captchas-online
tags:
- Company
- CAPTCHA
- CAPTCHA Solving
- reCAPTCHA
- Cloudflare Turnstile
- Automation
- Web Scraping
website: https://captchas.online
---
