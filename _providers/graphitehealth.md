---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - rate-limits
  - security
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
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://www.graphitehealth.io/
- group: operate
  title: ''
  type: Support
  url: https://www.graphitehealth.io/contact
- group: company
  title: ''
  type: Blog
  url: https://www.graphitehealth.io/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/graphitehealth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.graphitehealth.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.graphitehealth.io/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/graphite-health/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/graphite_health
- group: agent
  href: https://artifacts.apis.io/graphitehealth/llms/graphitehealth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/graphitehealth-llms.txt
- group: build
  href: https://artifacts.apis.io/graphitehealth/packages/graphitehealth-packages.yml
  title: ''
  type: Packages
  url: packages/graphitehealth-packages.yml
- group: design
  href: https://artifacts.apis.io/graphitehealth/conformance/graphitehealth-conformance.yml
  title: ''
  type: Conformance
  url: conformance/graphitehealth-conformance.yml
- group: auth
  href: https://artifacts.apis.io/graphitehealth/conformance/graphitehealth-conformance.yml
  title: ''
  type: Compliance
  url: conformance/graphitehealth-conformance.yml
- group: auth
  href: https://artifacts.apis.io/graphitehealth/security/graphitehealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/graphitehealth-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/graphitehealth/security/graphitehealth-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/graphitehealth-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/graphitehealth/security/graphitehealth-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/graphitehealth-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/graphitehealth/security/graphitehealth-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/graphitehealth-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/graphitehealth/plans/graphitehealth-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/graphitehealth-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/graphitehealth/rate-limits/graphitehealth-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/graphitehealth-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/graphitehealth/terms/graphitehealth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/graphitehealth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/graphitehealth/privacy/graphitehealth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/graphitehealth-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/graphitehealth/compliance/graphitehealth-compliance.yml
  title: ''
  type: Attestations
  url: compliance/graphitehealth-compliance.yml
- group: other
  href: https://artifacts.apis.io/graphitehealth/eligibility/graphitehealth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/graphitehealth-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/graphitehealth/ai-preferences/graphitehealth-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/graphitehealth-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/graphitehealth/data-license/graphitehealth-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/graphitehealth-data-license.yml
coverage:
  checked: '2026-09-02'
  detail: Graphite Health markets developer APIs, an SDK and a data sandbox on /platform and /marketplace, but /developers is a 308 redirect to that marketing page whose only call to action is a contact form — and the three API-shaped hosts that do exist in DNS (fhir.graphitehealth.io, labs-core.graphitehealth.io, id.graphitehealth.io) all refuse TCP 443 from the public internet, so the platform is reachable only from inside member health-system networks.
  evidence:
  - status: 308
    url: https://www.graphitehealth.io/developers
  - status: 200
    url: https://www.graphitehealth.io/marketplace
  - status: 0
    url: https://fhir.graphitehealth.io/metadata
  - status: 404
    url: https://www.graphitehealth.io/.well-known/api-catalog
  reason: sales-gate
  state: gated
created: '2026-09-02'
description: Graphite Health is a member-led, non-profit 501(c)(4) health-data infrastructure company founded by Intermountain Health, Presbyterian Healthcare Services and SSM Health, later joined by Kaiser Permanente and Emory Healthcare. It operates a platform that ingests, standardizes and integrates clinical data across member health systems — a connector library for clinical and external systems, a single interoperable data model, managed container runtimes, developer APIs and a data sandbox — and governs the S2 standard, an information standard encoding the operational semantics of health data whose adoption is funded by Gates Ventures. On top of the platform it runs an application marketplace whose apps must be certified under Graphite's Digital Hippocratic Oath. As of this profiling pass Graphite publishes no public developer documentation and no machine-readable contract; its FHIR, platform-core and identity hosts exist in DNS but refuse connections from the public internet.
image: https://www.graphitehealth.io/img/logo-alt.svg
layout: provider
modified: '2026-09-02'
name: Graphite Health
nav: Providers
network: true
overview: 'Graphite Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Data, Interoperability, and Clinical Data.


  Graphite Health''s developer surface includes support, engineering blog, and 22 more developer resources.'
plans:
- name: Graphite Health Plans Pricing
  plan_count: 0
  slug: graphitehealth-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Graphite Health Rate Limits
  slug: graphitehealth-rate-limits
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 12.1
      score: 25.1
      weight: 0.15
    base: 20.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.71
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 22.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/graphitehealth/graphitehealth-2026-10-11T105017.png
security:
- kind: domain-security
  name: Graphite Health Domain Security
  slug: graphitehealth-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Graphite Health Vulnerability Disclosure
  slug: graphitehealth-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Graphite Health Trust Center
  slug: graphitehealth-trust-center
  summary_line: SSAE 18 SOC 2 Type 1, SSAE 18 SOC 2 Type 2
slug: graphitehealth
tags:
- Company
- Healthcare
- Health Data
- Interoperability
- Clinical Data
- FHIR
- openEHR
- Data Standards
- Marketplace
- Non-Profit
- Digital Health
website: https://www.graphitehealth.io/
---
