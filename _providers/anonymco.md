---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - https://www.mozilla.org/en-US/anonym/
  - https://www.mozilla.org/en-US/anonym/how-it-works/
  - https://anonymportal.com/app-data-manager
  - '{''url'': ''https://anonymco.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.mozilla.org/en-US/anonym/ — a different registrable domain (anonymco.com -> mozilla.org), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/anonymco/security/anonymco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anonymco-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anonymco.com
- group: company
  title: ''
  type: About
  url: https://www.mozilla.org/en-US/anonym/about/
- group: company
  title: ''
  type: Blog
  url: https://www.mozilla.org/en-US/anonym/news/
- group: start
  title: ''
  type: Login
  url: https://anonymportal.com/app-data-manager
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mozilla.org/en-US/anonym/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mozilla.org/en-US/anonym/terms-and-conditions/
- group: auth
  href: https://artifacts.apis.io/anonymco/security/anonymco-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/anonymco-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/anonymco/security/anonymco-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/anonymco-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/anonymco/conformance/anonymco-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anonymco-conformance.yml
- group: auth
  href: https://artifacts.apis.io/anonymco/conformance/anonymco-conformance.yml
  title: ''
  type: Compliance
  url: conformance/anonymco-conformance.yml
- group: design
  href: https://artifacts.apis.io/anonymco/lifecycle/anonymco-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/anonymco-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/anonymco/plans/anonymco-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anonymco-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/anonymco/rate-limits/anonymco-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/anonymco-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/anonymco/llms/anonymco-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anonymco-llms.txt
- group: commercial
  href: https://artifacts.apis.io/anonymco/terms/anonymco-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anonymco-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anonymco/privacy/anonymco-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anonymco-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anonymco/eligibility/anonymco-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anonymco-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/anonymco/data-license/anonymco-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/anonymco-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: Anonym's API reference lives inside the customer Transparency Portal at anonymportal.com — an Angular SPA whose server returns the same 650-byte index.html for every path including /docs — and the gRPC backend it fronts, anonymapis.com (named in the portal's own CSP and environment config), resolves to an Azure address that refuses anonymous TCP connections on 443.
  evidence:
  - status: 200
    url: https://anonymportal.com/docs
  - status: 0
    url: https://anonymapis.com/openapi.json
  - status: 200
    url: https://anonymco.com/openapi.json
  - status: 404
    url: https://www.mozilla.org/en-US/anonym/pricing/
  reason: customer-only-docs
  state: gated
created: '2026-07-17'
description: 'Anonym is a privacy-preserving advertising technology platform now operated by Mozilla, sitting between advertisers and major publishers to measure and optimize ad performance without exposing individual user data. It uses confidential computing and privacy-enhancing techniques to run performance measurement and campaign optimization across platforms including TikTok, Snapchat, Pinterest, and Reddit, replacing costly custom data-sharing systems with a single privacy-compliant setup. Anonym was surfaced as a portfolio company of Norwest Venture Partners; its public surface is a marketing site (anonymco.com, which wildcard-redirects every path to mozilla.org/en-US/anonym/) and a customer login portal (anonymportal.com). No public API, developer portal, OpenAPI, GraphQL, AsyncAPI, MCP server, agent card, SDK or CLI is published. Contract discovery did identify the real backend: Anonym''s own Transparency Portal declares a gRPC API host at anonymapis.com in both its Content-Security-Policy
  connect-src and its published Angular environment config, but that host refuses anonymous connections, and the API reference Mozilla describes ("API Integrations", "Data Upload", a Knowledge Base) sits behind the customer login.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/anonymco.png
layout: provider
modified: '2026-08-12'
name: Anonym
nav: Providers
network: true
overview: 'Anonym is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, AdTech, Privacy, and Ad Measurement.


  Anonym''s developer surface includes engineering blog and 18 more developer resources.'
plans:
- name: Anonym Plans Pricing
  plan_count: 0
  slug: anonymco-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Anonym Rate Limits
  slug: anonymco-rate-limits
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 18.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.18
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 21.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: UK
      standard: uk-gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 3
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/anonymco/anonymco-2026-07-25T200307.png
security:
- kind: domain-security
  name: Anonym Domain Security
  slug: anonymco-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Anonym Vulnerability Disclosure
  slug: anonymco-vulnerability-disclosure
  summary_line: no policy recorded
slug: anonymco
tags:
- Company
- Advertising
- AdTech
- Privacy
- Ad Measurement
- Confidential Computing
- Mozilla
- Attribution
- Differential Privacy
- Trusted Execution Environment
- Marketing
website: https://anonymco.com
---
