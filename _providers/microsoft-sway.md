---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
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
    rate_limit_signal: documented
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
- description: Microsoft Sway is a presentation and storytelling application that enables creating interactive, web-based content. While Sway has limited direct API access, it integrates with Microsoft 365 for embed
  name: Microsoft Sway API
  slug: sway-api
artifact_total: 6
common:
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/en-us/msrc/bounty-safe-harbor
- group: auth
  href: https://artifacts.apis.io/microsoft-sway/well-known/microsoft-sway-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-sway-www-security.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-sway/well-known/microsoft-sway-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-sway-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-sway/well-known/microsoft-sway-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-sway-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-sway/hosts/microsoft-sway-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-sway-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-sway/vendors/microsoft-sway-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-sway-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.microsoft.com/
- group: company
  title: ''
  type: Website
  url: https://sway.cloud.microsoft/
- group: auth
  href: https://artifacts.apis.io/microsoft-sway/security/microsoft-sway-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-sway-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-sway/finops/microsoft-sway-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-sway-finops.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-sway/security/microsoft-sway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-sway-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/microsoft
- group: start
  title: ''
  type: Portal
  url: https://sway.cloud.microsoft/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.microsoft.com/en-us/marketplace
- group: commercial
  href: https://artifacts.apis.io/microsoft-sway/terms/microsoft-sway-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-sway-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsoft-sway/eligibility/microsoft-sway-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-sway-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-sway/ai-preferences/microsoft-sway-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-sway-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-sway/data-license/microsoft-sway-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-sway-data-license.yml
coverage:
  checked: '2026-11-12'
  detail: Sway is a consumer/Microsoft 365 web app at sway.cloud.microsoft with no published API, OpenAPI, or Microsoft Graph surface; the only machine endpoint seen (support.microsoft.com/mcp) is a generic Microsoft Support host answering 403.
  evidence:
  - status: 200
    url: https://sway.cloud.microsoft/
  - status: 400
    url: https://sway.cloud.microsoft/openapi.json
  - status: 403
    url: https://support.microsoft.com/mcp
  reason: no-developer-program
  state: none
created: '2024-01-01'
description: Microsoft Sway is a presentation and storytelling application that enables creating interactive, web-based content. It integrates with Microsoft 365 for sharing and embedding interactive presentations, newsletters, and reports across an organization.
finops:
- has_sources: false
  method: generated
  name: Microsoft Sway Finops
  primary_unit: request
  service_category: API
  slug: microsoft-sway-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microsoft-sway.png
layout: provider
modified: '2026-04-28'
name: Microsoft Sway
nav: Providers
network: true
overview: 'Microsoft Sway is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Content Creation, Microsoft, Microsoft 365, Presentations, and Storytelling.


  Microsoft Sway''s developer surface includes documentation, developer portal, support, and 18 more developer resources.'
plans:
- name: Microsoft Sway Plans Pricing
  plan_count: 0
  slug: microsoft-sway-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Microsoft Sway Rate Limits
  slug: microsoft-sway-rate-limits
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 18.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.03
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 67.9
    operational_transparency: 14.3
  previous_composite: 20.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/microsoft-sway/microsoft-sway-2026-06-20T185537.png
security:
- kind: domain-security
  name: Microsoft Sway Domain Security
  slug: microsoft-sway-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Sway Vulnerability Disclosure
  slug: microsoft-sway-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: microsoft-sway
tags:
- Content Creation
- Microsoft
- Microsoft 365
- Presentations
- Storytelling
- Productivity
website: https://sway.cloud.microsoft/
---
