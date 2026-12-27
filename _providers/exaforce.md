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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.exaforce.com/blogs
- group: company
  title: ''
  type: BlogRSS
  url: https://www.exaforce.com/blogs/rss.xml
- group: company
  title: ''
  type: Website
  url: https://exaforce.com
- group: company
  title: ''
  type: Blog
  url: https://exaforce.com/blogs
- group: operate
  title: ''
  type: Support
  url: https://exaforce.com/contact-us
- group: start
  title: ''
  type: Login
  url: https://login.us.app.exaforce.io/select-tenant
- group: commercial
  title: ''
  type: TermsOfService
  url: https://exaforce.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://exaforce.com/policies/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://www.exaforcestatus.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.exaforce.com/
- group: auth
  href: https://artifacts.apis.io/exaforce/security/exaforce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exaforce-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/exaforce/terms/exaforce-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/exaforce-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/exaforce/privacy/exaforce-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/exaforce-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/exaforce/compliance/exaforce-compliance.yml
  title: ''
  type: Attestations
  url: compliance/exaforce-compliance.yml
- group: other
  href: https://artifacts.apis.io/exaforce/eligibility/exaforce-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/exaforce-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/exaforce/ai-preferences/exaforce-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/exaforce-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/exaforce/data-license/exaforce-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/exaforce-data-license.yml
created: '2026-07-17'
description: Exaforce is a security operations platform that pairs AI agents with a unified data layer to help teams detect, triage, investigate, and respond to threats faster. Its four autonomous "Exabot" agents (Detect, Triage, Investigate, and Respond) automate SOC workflows across 100+ data sources spanning cloud, identity, endpoint, SaaS, and code repositories, and can run as a self-operated platform or as a managed detection and response (MDR) service staffed by expert analysts working alongside the AI 24/7. Exaforce positions itself as an agentic-SOC alternative to traditional SIEM tooling while retaining integration compatibility. The company is backed by Mayfield and profiled in the API Evangelist network. No public developer API or reference documentation is currently published; this profile captures the company's public web, security, and trust surface.
image: https://cdn.prod.website-files.com/67d895a4a98745273854676e/6903c255b37fa747f21907e0_Exaforce-Logo.png
layout: provider
modified: '2026-10-06'
name: Exaforce
nav: Providers
network: true
overview: 'Exaforce is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Security Operations, and SOC.


  Exaforce''s developer surface includes engineering blog, support, and 15 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    base: 17.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.51
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 17.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/exaforce/exaforce-2026-07-25T213837.png
security:
- kind: domain-security
  name: Exaforce Domain Security
  slug: exaforce-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Exaforce Trust Center
  slug: exaforce-trust-center
  summary_line: trust center published
slug: exaforce
tags:
- Company
- Security
- Cybersecurity
- Security Operations
- SOC
- SIEM
- Threat Detection
- Incident Response
- Artificial Intelligence
- AI Agents
- Managed Detection and Response
- Cloud Security
website: https://exaforce.com
---
