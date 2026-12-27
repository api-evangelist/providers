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
  type: Website
  url: https://www.hihello.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hihello.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hihello.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hihello.com/legal/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.hihello.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.hihello.com/
- group: start
  title: ''
  type: Login
  url: https://www.hihello.com/app
- group: auth
  title: ''
  type: Security
  url: https://www.hihello.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.hihello.com/security
- group: auth
  href: https://artifacts.apis.io/hihello/security/hihello-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hihello-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hihello/security/hihello-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hihello-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/hihello/terms/hihello-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hihello-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hihello/privacy/hihello-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hihello-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hihello/compliance/hihello-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hihello-compliance.yml
- group: other
  href: https://artifacts.apis.io/hihello/eligibility/hihello-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hihello-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hihello/ai-preferences/hihello-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hihello-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hihello/data-license/hihello-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hihello-data-license.yml
created: '2026-07-17'
description: HiHello is a digital business card and professional-presence platform that lets individuals and teams create, share, and manage modern contact cards, email signatures, and virtual backgrounds. It replaces paper business cards with QR-code and link-based sharing, captures inbound contacts, and syncs them into CRMs and address books. For organizations it adds branded team cards, centralized administration, SSO (OAuth 2.0 and SAML), SCIM/HRIS provisioning, and analytics. HiHello integrates with tools such as Salesforce, HubSpot, Microsoft Dynamics, Google Contacts, Outlook, Zapier, and Okta. The company was surfaced as a Foundry Group portfolio company and added to the API Evangelist network. HiHello does not currently publish a public developer API, SDKs, or API documentation; integration is delivered through pre-built connectors and enterprise identity protocols.
image: https://cdn.prod.website-files.com/5e26302469ca1d0fbae4a601/6a21c1a46b9a0b2b71680dd4_HiHello-professional-presence-platform-enterprise-brands.png
layout: provider
modified: '2026-07-19'
name: HiHello
nav: Providers
network: true
overview: 'HiHello is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Digital Business Cards, Contact Management, and Networking.


  HiHello''s developer surface includes pricing, engineering blog, support, and 14 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 21.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.11
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 22.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hihello/hihello-2026-07-25T221220.png
security:
- kind: domain-security
  name: HiHello Domain Security
  slug: hihello-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: HiHello Trust Center
  slug: hihello-trust-center
  summary_line: SOC 2 Type II, GDPR, EU-US Data Privacy Framework, UK Extension to the EU-US Data Privacy Framework, Swiss-US Data Privacy Framework
slug: hihello
tags:
- Company
- Software-as-a-Service
- Digital Business Cards
- Contact Management
- Networking
- Professional Presence
- CRM Integration
- Enterprise
website: https://www.hihello.com
---
