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
  title: ''
  type: Compliance
  url: https://www.mosaicvoice.ai/security
- group: other
  href: https://artifacts.apis.io/mosaicvoice/hosts/mosaicvoice-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mosaicvoice-hosts.yml
- group: other
  href: https://artifacts.apis.io/mosaicvoice/vendors/mosaicvoice-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mosaicvoice-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mosaicvoice.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://www.mosaicvoice.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mosaicvoice.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://app.mosaicvoice.ai/auth/login
- group: company
  title: ''
  type: Blog
  url: https://www.mosaicvoice.ai/blog
- group: auth
  href: https://artifacts.apis.io/mosaicvoice/security/mosaicvoice-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mosaicvoice-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mosaicvoice/security/mosaicvoice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mosaicvoice-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mosaicvoice.ai/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://mosaicvoice.ai/
  reason: no-developer-program
  state: none
created: '2026-12-22'
description: MosaicVoice provides real‑time AI agent assistance and automated quality‑assurance solutions for contact centers. Its platform offers on‑the‑fly guidance, objection handling, compliance monitoring, call summarization and analytics, and integrates with dialers and CRMs without code. The service is used by contact centers in healthcare, utilities, hospitality and business‑process outsourcing to accelerate training, improve compliance and enhance customer experiences.
image: https://www.mosaicvoice.ai/assets/og-default-0cd47605.png
layout: provider
modified: '2026-12-22'
name: MosaicVoice
nav: Providers
network: true
overview: 'MosaicVoice is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Contact Center, Artificial Intelligence, Real-time Assist, Quality Assurance, and Analytics.


  MosaicVoice''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 14.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.09
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MosaicVoice Domain Security
  slug: mosaicvoice-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: MosaicVoice Trust Center
  slug: mosaicvoice-trust-center
  summary_line: SOC 2, PCI DSS, HIPAA, GDPR
slug: mosaicvoice
tags:
- Contact Center
- Artificial Intelligence
- Real-time Assist
- Quality Assurance
- Analytics
- No-Code
- CRM Integration
- BPO
website: https://mosaicvoice.ai/
---
