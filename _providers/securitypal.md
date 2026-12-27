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
  type: Blog
  url: https://www.securitypalhq.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.securitypalhq.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/securitypal/security/securitypal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/securitypal-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/securitypal/security/securitypal-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/securitypal-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://assurance.securitypal.com/
- group: company
  title: ''
  type: Website
  url: https://securitypalhq.com
- group: company
  title: ''
  type: Blog
  url: https://securitypalhq.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.securitypalhq.com/login
- group: start
  title: ''
  type: SignUp
  url: https://securitypalhq.com/get-in-touch
- group: commercial
  title: ''
  type: TermsOfService
  url: https://securitypalhq.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://securitypalhq.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/securitypal/terms/securitypal-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/securitypal-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/securitypal/privacy/securitypal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/securitypal-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/securitypal/compliance/securitypal-compliance.yml
  title: ''
  type: Attestations
  url: compliance/securitypal-compliance.yml
- group: other
  href: https://artifacts.apis.io/securitypal/eligibility/securitypal-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/securitypal-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/securitypal/data-license/securitypal-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/securitypal-data-license.yml
created: '2026-07-17'
description: SecurityPal AI is a cybersecurity assurance management platform that pairs AI agents with certified human experts to automate security questionnaires, vendor risk assessments (TPRM), audit response preparation, Trust Center management, and broader GRC workflows for regulated industries including healthcare, financial services, technology, and manufacturing. The platform advertises 700+ native integrations (Salesforce, Okta, Jira, Slack, Microsoft Teams, HubSpot, Zendesk, Google Workspace, and more) and offers three service tiers (Basecamp self-serve AI, Summit AI-plus-concierge, and Everest fully managed). SecurityPal is a Craft Ventures portfolio company. No public developer API or documentation is published at this time; this profile captures the company identity, public web properties, domain-security posture, and Trust Center.
image: https://securitypalhq.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: SecurityPal
nav: Providers
network: true
overview: 'SecurityPal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Compliance, GRC, and Vendor Risk.


  SecurityPal''s developer surface includes engineering blog, signup flow, and 14 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    base: 17.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.69
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 17.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/securitypal/securitypal-2026-09-02T154723.png
security:
- kind: domain-security
  name: SecurityPal Domain Security
  slug: securitypal-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: SecurityPal Trust Center
  slug: securitypal-trust-center
  summary_line: SOC 2 Type 2, GDPR, CCPA
slug: securitypal
tags:
- Company
- Security
- Compliance
- GRC
- Vendor Risk
- Trust Center
- Questionnaire Automation
- Cybersecurity
website: https://securitypalhq.com
---
