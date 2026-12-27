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
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.darwingov.com/
- group: company
  title: ''
  type: Blog
  url: https://www.darwingov.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.darwingov.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.darwingov.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.darwingov.com/terms-of-use
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/darwin-ai-for-gov/
- group: auth
  href: https://artifacts.apis.io/darwin/security/darwin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/darwin-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/darwin/terms/darwin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/darwin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/darwin/privacy/darwin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/darwin-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/darwin/eligibility/darwin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/darwin-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/darwin/ai-preferences/darwin-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/darwin-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/darwin/data-license/darwin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/darwin-data-license.yml
created: '2026-07-17'
description: Darwin AI is an AI governance platform built exclusively for state, local, and education (SLED) government agencies, providing a centralized, secure hub for the public sector to safely adopt, manage, and govern AI tools while ensuring compliance, accountability, and public records requirements are met. The platform serves IT departments, innovation and digital services teams, city and county management, and data governance professionals across municipal and state government. Its core product surface includes the Control Center, which delivers cross-departmental visibility into AI usage along with records management and FOIA compliance tracking; the Policy Wizard, which helps agencies establish and refine AI policies aligned to regulatory requirements using 30+ policy frameworks and 15+ city and county regulation packs; Risk Management, which detects unauthorized or unvetted AI applications; the AI Navigator, which monitors departmental adoption patterns and surfaces actionable
  insights; and the Marketplace, an organization-wide hub of approved AI applications. Darwin AI was named to Government Technology's 2026 GovTech 100. The company also publishes a free public Policy Wizard tool. Darwin is backed by Insight Partners and was added to the API Evangelist network as a government-sector company profile. As of this enrichment pass Darwin publishes no public API, developer portal, SDKs, or OpenAPI, so this profile captures identity and domain-security posture only.
image: https://cdn.prod.website-files.com/674988313ec1e57f3bac35bc/6877ce76ed05a58e2e036142_Frame%2010.png
layout: provider
modified: '2026-07-18'
name: Darwin
nav: Providers
network: true
overview: 'Darwin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government, Artificial Intelligence, AI Governance, and Public Sector.


  Darwin''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.5
      facet: regulatory
      mean: 13.3
      score: 10.0
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.11
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/darwin/darwin-2026-07-25T211220.png
security:
- kind: domain-security
  name: Darwin Domain Security
  slug: darwin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: darwin
tags:
- Company
- Government
- Artificial Intelligence
- AI Governance
- Public Sector
- Compliance
- GovTech
- Policy
website: https://www.darwingov.com/
---
