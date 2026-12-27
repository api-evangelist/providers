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
  href: https://artifacts.apis.io/vesence/security/vesence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vesence-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vesence/security/vesence-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vesence-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vesence/security/vesence-trust-center.yml
  title: ''
  type: Compliance
  url: security/vesence-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.vesence.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.vesence.com/support
- group: operate
  title: ''
  type: Support
  url: https://www.vesence.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.vesence.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.vesence.com/free-trial
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vesence.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vesence.com/privacy
- group: commercial
  href: https://artifacts.apis.io/vesence/terms/vesence-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vesence-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vesence/privacy/vesence-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vesence-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vesence/compliance/vesence-compliance.yml
  title: ''
  type: Attestations
  url: compliance/vesence-compliance.yml
- group: other
  href: https://artifacts.apis.io/vesence/eligibility/vesence-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vesence-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vesence/ai-preferences/vesence-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vesence-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vesence/data-license/vesence-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vesence-data-license.yml
created: '2026-07-17'
description: Vesence builds agentic AI for professional-services firms that works directly inside Microsoft Office. Its agents operate in Word, Excel, PowerPoint and Outlook, plus a web app, reviewing emails, documents and projects before they leave the firm and turning Microsoft Word into a purpose-built workspace for high-stakes drafting, quality assurance and knowledge work. Vesence connects to SharePoint, OneDrive, Outlook, Teams and document-management systems so agents work with a firm's existing files and context, with every edit traceable through tracked changes. Trusted by law firms, banks and investors, Vesence targets transactional legal work such as fund formation, M&A and corporate matters. It is a Y Combinator-backed startup surfaced through the venture portfolios of Creandum and Emergence Capital.
image: https://www.vesence.com/images/socials.png
layout: provider
modified: '2026-07-21'
name: Vesence
nav: Providers
network: true
overview: 'Vesence is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Legal Tech, and Professional Services.


  Vesence''s developer surface includes documentation, support, engineering blog, signup flow, and 12 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 20.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.88
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 19.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vesence/vesence-2026-09-02T165816.png
security:
- kind: domain-security
  name: Vesence Domain Security
  slug: vesence-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Vesence Trust Center
  slug: vesence-trust-center
  summary_line: SOC 2 Type II, GDPR
slug: vesence
tags:
- Company
- Artificial Intelligence
- AI Agents
- Legal Tech
- Professional Services
- Microsoft Office
- Document Automation
website: https://www.vesence.com/
---
