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
  url: https://www.change.org
- group: operate
  title: ''
  type: Support
  url: https://help.change.org/en_US
- group: company
  title: ''
  type: Blog
  url: https://www.change.org/l/us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.change.org/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.change.org/policies/privacy
- group: agent
  href: https://artifacts.apis.io/change/well-known/change-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/change-well-known.yml
- group: auth
  href: https://artifacts.apis.io/change/well-known/change-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/change-security.txt
- group: auth
  href: https://artifacts.apis.io/change/security/change-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/change-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/change/security/change-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/change-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/change
- group: agent
  href: https://artifacts.apis.io/change/llms/change-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/change-llms.txt
- group: commercial
  href: https://artifacts.apis.io/change/terms/change-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/change-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/change/privacy/change-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/change-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/change/eligibility/change-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/change-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/change/ai-preferences/change-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/change-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/change/data-license/change-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/change-data-license.yml
created: '2026-07-17'
description: Change.org is an independent, nonprofit-owned social-change platform where anyone can start, sign, and win petitions. With over 500 million users worldwide, it lets people launch campaigns on social, political, and community issues, collect signatures, engage decision makers, and reach the media to drive real-world outcomes. Surfaced as a portfolio company of Slow Ventures and profiled in the API Evangelist network. Change.org's historical public developer/petitions API has been deprecated and is no longer maintained; no first-party OpenAPI, SDK, or hosted MCP server is currently published.
image: https://static.change.org/favicon/favicon-400x400.png
layout: provider
modified: '2026-07-18'
name: Change.org
nav: Providers
network: true
overview: 'Change.org is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Non-Profit, Petitions, Advocacy, and Social Impact.


  Change.org''s developer surface includes support, engineering blog, and 14 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.45
      facet: regulatory
      mean: 13.3
      score: 23.0
      weight: 0.15
    base: 14.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.01
  coverage:
    artifact_dirs: 12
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
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 16.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/change/change-2026-07-25T205032.png
security:
- kind: domain-security
  name: Change.org Domain Security
  slug: change-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Change.org Vulnerability Disclosure
  slug: change-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: change
tags:
- Company
- Non-Profit
- Petitions
- Advocacy
- Social Impact
- Civic Engagement
- Social Change
website: https://www.change.org
---
