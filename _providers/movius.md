---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Admin/management REST API for MultiLine, used to connect external applications to a Movius organization. Supports provisioning and managing API users, assigning and reassigning business numbers, confi
  name: MultiLine Management REST API
  slug: multiline-management-rest-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/movius/security/movius-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/movius-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/movius/authentication/movius-authentication.yml
  title: ''
  type: Authentication
  url: authentication/movius-authentication.yml
- group: design
  href: https://artifacts.apis.io/movius/conformance/movius-conformance.yml
  title: ''
  type: Conformance
  url: conformance/movius-conformance.yml
- group: design
  href: https://artifacts.apis.io/movius/lifecycle/movius-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/movius-lifecycle.yml
- group: company
  title: ''
  type: Website
  url: https://movius.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.moviuscorp.com/help
- group: docs
  title: ''
  type: Documentation
  url: https://help.moviuscorp.com/help
- group: docs
  title: ''
  type: APIReference
  url: https://help.moviuscorp.com/help/add-api-user
- group: start
  title: ''
  type: GettingStarted
  url: https://help.moviuscorp.com/help/installation
- group: operate
  title: ''
  type: Support
  url: https://help.moviuscorp.com/help
- group: company
  title: ''
  type: Blog
  url: https://movius.ai/blog/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.moviuscorp.net/
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.moviuscorp.com/help/product-docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://movius.ai/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://movius.ai/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://movius.ai/security-compliance/
- group: auth
  title: ''
  type: TrustCenter
  url: https://movius.ai/security-compliance/
- group: commercial
  href: https://artifacts.apis.io/movius/terms/movius-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/movius-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/movius/privacy/movius-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/movius-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/movius/compliance/movius-compliance.yml
  title: ''
  type: Attestations
  url: compliance/movius-compliance.yml
- group: other
  href: https://artifacts.apis.io/movius/eligibility/movius-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/movius-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/movius/data-license/movius-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/movius-data-license.yml
created: '2026-07-17'
description: Movius is a secure enterprise mobile communications company whose flagship product, MultiLine, gives employees a separate, compliant business identity (voice, SMS, MMS, and social messaging across WhatsApp, WeChat, Line, and Microsoft Teams) on their personal phones. Marketed as SCaaS (Secure Communication as a Service), the platform is built for regulated industries such as financial services, healthcare, and government, capturing and archiving all communications for FINRA, SEC, MiFID II, FCA COBS, HIPAA, and GDPR compliance. Movius exposes an admin/management REST API through its Management Portal that lets external applications provision and manage API users, assign and reassign numbers, configure compliance policies, and pull reports and communication records into cloud archival systems, alongside packaged integrations for Salesforce and Microsoft Teams.
image: https://movius.ai/wp-content/uploads/2021/09/movius-logo.png
layout: provider
modified: '2026-07-20'
name: Movius
nav: Providers
network: true
overview: 'Movius is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Communications, Messaging, Mobile, and Telecommunications.


  Movius'' developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, changelog, and 15 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.22
      facet: regulatory
      mean: 20.4
      score: 21.9
      weight: 0.15
    base: 21.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.1
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 22.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: fedramp
    - jurisdiction: US
      standard: fisma
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/movius/movius-2026-08-07T184403.png
security:
- kind: authentication
  name: Movius Authentication
  slug: movius-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Movius Domain Security
  slug: movius-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Movius Trust Center
  slug: movius-trust-center
  summary_line: SOC 2 Type 2, ISO 27001, ISO 9001, HIPAA, HITECH, FedRAMP, GovRAMP, FISMA, PCI DSS, GDPR, FIPS 140-2 Level 3
slug: movius
tags:
- Company
- Communications
- Messaging
- Mobile
- Telecommunications
- Compliance
- Security
- Voice
- SMS
- Enterprise
website: https://movius.ai/
---
