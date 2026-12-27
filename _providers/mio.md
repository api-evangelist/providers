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
- group: auth
  href: https://artifacts.apis.io/mio/security/mio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.m.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.m.io/
- group: docs
  title: ''
  type: Documentation
  url: https://messageio.atlassian.net/servicedesk/customer/portals
- group: operate
  title: ''
  type: Support
  url: https://messageio.atlassian.net/servicedesk/customer/portals
- group: operate
  title: ''
  type: HelpCenter
  url: https://messageio.atlassian.net/servicedesk/customer/portals
- group: company
  title: ''
  type: Blog
  url: https://www.m.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.m.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.m.io/contact-sales
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.m.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.m.io/terms
- group: auth
  title: ''
  type: Security
  url: https://www.m.io/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.m.io/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.m.io/security
- group: agent
  href: https://artifacts.apis.io/mio/llms/mio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mio-llms.txt
- group: commercial
  href: https://artifacts.apis.io/mio/terms/mio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mio/privacy/mio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mio/compliance/mio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mio-compliance.yml
- group: other
  href: https://artifacts.apis.io/mio/eligibility/mio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mio/data-license/mio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mio-data-license.yml
created: '2026-07-17'
description: Mio is a collaboration interoperability platform that connects the leading enterprise messaging tools so teams on different platforms can work together without switching apps. Positioned as Google's official interoperability partner, Mio provides API-based middleware that relays messages, files, and directory information between Google Chat, Microsoft Teams, Slack, and Zoom Team Chat. Its products include Chat Sync (cross-platform messaging), External Chat Sync (partner/federated collaboration), Directory Sync (bidirectional user directory synchronization), and File Sync (shared Google Drive and SharePoint links). Mio runs as native middleware built directly with the platform vendors, never persistently stores user messages or files, encrypts data in transit with TLS 1.2+ and at rest with AES-256, and holds SOC 2 Type II certification with GDPR and CCPA controls. Mio is sold as an enterprise offering rather than a self-serve public developer API; this profile captures its public
  web, security, and support surface.
image: https://www.m.io/favicon.ico
layout: provider
modified: '2026-07-20'
name: Mio
nav: Providers
network: true
overview: 'Mio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Collaboration, Interoperability, Messaging, and Enterprise.


  Mio''s developer surface includes documentation, support, engineering blog, pricing, signup flow, and 15 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 25.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.97
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 26.0
  provenance: null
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mio/mio-2026-08-07T183701.png
security:
- kind: domain-security
  name: Mio Domain Security
  slug: mio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Mio Trust Center
  slug: mio-trust-center
  summary_line: SOC 2 Type II, GDPR, CCPA
slug: mio
tags:
- Company
- Collaboration
- Interoperability
- Messaging
- Enterprise
- Directory Sync
- Google Workspace
- Microsoft 365
- Slack
- Zoom
website: https://www.m.io/
---
