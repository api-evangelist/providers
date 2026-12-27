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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The Digital Shadows SearchLight Portal API — the REST surface behind the SearchLight / GreyMatter DRP portal. Exposes incidents, intelligence incidents, intelligence threats, data breaches and breach '
  name: SearchLight Portal API
  slug: searchlight-portal-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/digital-shadows/security/digital-shadows-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/digital-shadows-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reliaquest.com/solutions/digital-risk-protection/
- group: start
  title: ''
  type: Portal
  url: https://portal-digitalshadows.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/digitalshadows
- group: company
  title: ''
  type: Blog
  url: https://reliaquest.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reliaquest.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.digitalshadows.com/
- group: design
  href: https://artifacts.apis.io/digital-shadows/lifecycle/digital-shadows-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/digital-shadows-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/digital-shadows/packages/digital-shadows-packages.yml
  title: ''
  type: Packages
  url: packages/digital-shadows-packages.yml
- group: build
  href: https://artifacts.apis.io/digital-shadows/packages/digital-shadows-packages.yml
  title: ''
  type: SDKs
  url: packages/digital-shadows-packages.yml
- group: build
  href: https://artifacts.apis.io/digital-shadows/cli/digital-shadows-cli.yml
  title: ''
  type: CLI
  url: cli/digital-shadows-cli.yml
- group: auth
  href: https://artifacts.apis.io/digital-shadows/authentication/digital-shadows-authentication.yml
  title: ''
  type: Authentication
  url: authentication/digital-shadows-authentication.yml
- group: design
  href: https://artifacts.apis.io/digital-shadows/conventions/digital-shadows-conventions.yml
  title: ''
  type: Conventions
  url: conventions/digital-shadows-conventions.yml
- group: design
  href: https://artifacts.apis.io/digital-shadows/errors/digital-shadows-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/digital-shadows-problem-types.yml
- group: design
  href: https://artifacts.apis.io/digital-shadows/data-model/digital-shadows-data-model.yml
  title: ''
  type: DataModel
  url: data-model/digital-shadows-data-model.yml
- group: design
  href: https://artifacts.apis.io/digital-shadows/conformance/digital-shadows-conformance.yml
  title: ''
  type: Conformance
  url: conformance/digital-shadows-conformance.yml
- group: agent
  href: https://artifacts.apis.io/digital-shadows/llms/digital-shadows-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/digital-shadows-llms.txt
- group: commercial
  href: https://artifacts.apis.io/digital-shadows/plans/digital-shadows-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/digital-shadows-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/digital-shadows/rate-limits/digital-shadows-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/digital-shadows-rate-limits.yml
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/digital-shadows_stock/
- group: other
  href: https://artifacts.apis.io/digital-shadows/privacy/digital-shadows-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/digital-shadows-privacy-policy.yml
created: '2026-08-12'
description: Digital Shadows is a London-founded digital risk protection (DRP) company whose SearchLight platform monitors the open, deep and dark web for data leakage, exposed credentials, brand impersonation, exposed infrastructure and threat-actor activity affecting a customer's organization. ReliaQuest acquired Digital Shadows in July 2022 and the entity now trades as ReliaQuest UK Limited, with SearchLight folded into ReliaQuest GreyMatter Digital Risk Protection. The SearchLight Portal API remains live at portal-digitalshadows.com/api/ and is consumed by first-party tooling (the shadowline Python CLI and the Splunk SOAR connector) and by a wide third-party integration surface (Cortex XSOAR, ThreatConnect, Splunk, Sekoia, Axonius, TheHive, Atlassian Marketplace). The API reference itself is published only inside the authenticated customer portal.
image: https://avatars.githubusercontent.com/u/11042971?v=4
layout: provider
modified: '2026-08-12'
name: Digital Shadows
nav: Providers
network: true
overview: 'Digital Shadows is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Threat Intelligence, Digital Risk Protection, and Dark Web Monitoring.


  Digital Shadows'' developer surface includes developer portal, engineering blog, CLI, authentication, and 17 more developer resources.'
plans:
- name: Digital Shadows Plans Pricing
  plan_count: 0
  slug: digital-shadows-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Digital Shadows Rate Limits
  slug: digital-shadows-rate-limits
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 21.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.73
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 21.7
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/digital-shadows/digital-shadows-2026-09-02T145238.png
security:
- kind: authentication
  name: Digital Shadows Authentication
  slug: digital-shadows-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Digital Shadows Domain Security
  slug: digital-shadows-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: digital-shadows
tags:
- Company
- Cybersecurity
- Threat Intelligence
- Digital Risk Protection
- Dark Web Monitoring
- Data Breaches
- Brand Protection
- Security Operations
- Vulnerability Intelligence
website: https://reliaquest.com/solutions/digital-risk-protection/
---
