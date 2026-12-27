---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/elpha-secure/plans/elpha-secure-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/elpha-secure-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/elpha-secure/rate-limits/elpha-secure-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/elpha-secure-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.elphasecure.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.elphasecure.com/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.elphasecure.com/rss/
- group: operate
  title: ''
  type: Support
  url: https://help.elphasecure.com/en
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.elphasecure.com/en
- group: start
  title: ''
  type: Login
  url: https://my.elphasecure.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.elphasecure.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.elphasecure.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/elphasecure
- group: company
  title: ''
  type: Newsroom
  url: https://www.elphasecure.com/newsroom
- group: auth
  title: ''
  type: Compliance
  url: https://www.elphasecure.com/about
- group: design
  href: https://artifacts.apis.io/elpha-secure/conformance/elpha-secure-conformance.yml
  title: ''
  type: Conformance
  url: conformance/elpha-secure-conformance.yml
- group: agent
  href: https://artifacts.apis.io/elpha-secure/llms/elpha-secure-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elpha-secure-llms.txt
- group: auth
  href: https://artifacts.apis.io/elpha-secure/security/elpha-secure-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elpha-secure-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/elpha-secure/terms/elpha-secure-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/elpha-secure-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/elpha-secure/privacy/elpha-secure-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/elpha-secure-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/elpha-secure/compliance/elpha-secure-compliance.yml
  title: ''
  type: Attestations
  url: compliance/elpha-secure-compliance.yml
- group: other
  href: https://artifacts.apis.io/elpha-secure/eligibility/elpha-secure-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/elpha-secure-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/elpha-secure/ai-preferences/elpha-secure-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/elpha-secure-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/elpha-secure/data-license/elpha-secure-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/elpha-secure-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: Elpha Secure's Terms of Service section 9 defines "Elpha Secure API's" as SOAP- or REST-based interfaces and says Sample Code and API documentation sit on "the Site" for third parties building integrations, but no such page is publicly linked or reachable — the only entry point is the my.elphasecure.com portal sign-in behind a broker appointment, and api/docs/developer.elphasecure.com do not resolve at all.
  evidence:
  - status: 200
    url: https://www.elphasecure.com/terms
  - status: 200
    url: https://my.elphasecure.com/
  - status: 404
    url: https://www.elphasecure.com/openapi.json
  - status: 0
    url: https://developer.elphasecure.com/
  reason: customer-only-docs
  state: gated
created: '2026-08-12'
description: Elpha Secure is a New York-based cyber insurance managing general agent (MGA) for small and midsize businesses that bundles a first-party cybersecurity software agent with the insurance policy itself. The Elpha Agent ships endpoint detection and response, Malware Guard anti-malware, encrypted offsite backup, multi-factor authentication for remote desktop access, email security (ES Mail), financial fraud detection, vulnerability and security-posture scoring, and XDR integrations with SentinelOne, Sophos, Trend Micro and CrowdStrike, all managed from the Elpha Secure Portal. Policies are distributed through appointed brokers who quote and bind in the broker portal. Elpha Secure publishes no public developer portal, API reference or machine-readable specification; its Terms of Service define "Elpha Secure API's" as SOAP- or REST-based interfaces made available to customers and integrators under agreement.
image: https://cdn.prod.website-files.com/613b6b937db59c019880acd9/6195561e2839dc1c1ad55691_OpenGraph%20Img.jpg
layout: provider
modified: '2026-08-12'
name: Elpha Secure
nav: Providers
network: true
overview: 'Elpha Secure is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Cyber Insurance, Insurance, and Insurtech.


  Elpha Secure''s developer surface includes engineering blog, support, and 20 more developer resources.'
plans:
- name: Elpha Secure Plans Pricing
  plan_count: 0
  slug: elpha-secure-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Elpha Secure Rate Limits
  slug: elpha-secure-rate-limits
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 16.6
      score: 18.0
      weight: 0.15
    base: 21.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.0
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 22.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/elpha-secure/elpha-secure-2026-09-02T145346.png
security:
- kind: domain-security
  name: Elpha Secure Domain Security
  slug: elpha-secure-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: elpha-secure
tags:
- Company
- Cybersecurity
- Cyber Insurance
- Insurance
- Insurtech
- Endpoint Security
- Managed Detection and Response
- Email Security
- Backup and Recovery
- Risk Management
- Small Business
website: https://www.elphasecure.com/
---
