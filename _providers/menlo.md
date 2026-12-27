---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.menlosecurity.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/menlo/security/menlo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/menlo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.menlosecurity.com/
- group: company
  title: ''
  type: Blog
  url: https://www.menlosecurity.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.menlosecurity.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://csportal.menlosecurity.com/hc/en-us
- group: auth
  href: https://artifacts.apis.io/menlo/security/menlo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/menlo-trust-center.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.menlosecurity.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.menlosecurity.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/menlo/llms/menlo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/menlo-llms.txt
- group: commercial
  href: https://artifacts.apis.io/menlo/terms/menlo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/menlo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/menlo/privacy/menlo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/menlo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/menlo/eligibility/menlo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/menlo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/menlo/ai-preferences/menlo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/menlo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/menlo/data-license/menlo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/menlo-data-license.yml
created: '2026-07-17'
description: Menlo Security is a cybersecurity company that secures the enterprise browser, positioning the browser as the point of control for protecting both human users and AI agents. Its cloud-native Secure Enterprise Browser and Menlo Cloud Security Platform apply remote browser isolation to prevent zero-day phishing, ransomware, and malware from ever reaching the endpoint. The platform spans AI agent security and governance, AI Adaptive DLP (data loss prevention), file security for downloads and uploads, zero-trust remote access to private applications, and threat prevention. Menlo Security is headquartered in Mountain View, California and is backed by investors including General Catalyst, Vista Equity Partners, JPMorgan, American Express Ventures, and HSBC. Menlo does not publish a public developer API or OpenAPI surface; administration is handled through its cloud console and a customer support portal.
image: https://www.menlosecurity.com/hubfs/menlo-security-logo.svg
layout: provider
modified: '2026-10-06'
name: Menlo Security
nav: Providers
network: true
overview: 'Menlo Security is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Browser Security, and Enterprise Browser.


  Menlo Security''s developer surface includes engineering blog, pricing, support, and 12 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 16.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.68
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 16.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/menlo/menlo-2026-08-07T172521.png
security:
- kind: domain-security
  name: Menlo Security Domain Security
  slug: menlo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Menlo Security Trust Center
  slug: menlo-trust-center
  summary_line: trust center published
slug: menlo
tags:
- Company
- Security
- Cybersecurity
- Browser Security
- Enterprise Browser
- Browser Isolation
- Zero Trust
- Data Loss Prevention
- AI Agent Security
- Threat Prevention
website: https://www.menlosecurity.com/
---
