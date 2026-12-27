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
  href: https://artifacts.apis.io/arena-intelligence/well-known/arena-intelligence-clarity-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arena-intelligence-clarity-security.txt
- group: build
  href: https://artifacts.apis.io/arena-intelligence/integrations/arena-intelligence-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/arena-intelligence-integration-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://platform.arena.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://help.arena.ai/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.arena.ai/
- group: start
  title: ''
  type: SignUp
  url: https://platform.arena.ai/signup?returnTo=%2Fdashboard
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://platform.arena.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lmarena
- group: company
  title: ''
  type: Blog
  url: https://arena.ai/blog
- group: auth
  href: https://artifacts.apis.io/arena-intelligence/well-known/arena-intelligence-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arena-intelligence-security.txt
- group: agent
  href: https://artifacts.apis.io/arena-intelligence/well-known/arena-intelligence-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arena-intelligence-well-known.yml
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/arena-intelligence/hosts/arena-intelligence-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arena-intelligence-hosts.yml
- group: other
  href: https://artifacts.apis.io/arena-intelligence/vendors/arena-intelligence-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arena-intelligence-vendors.yml
- group: auth
  href: https://artifacts.apis.io/arena-intelligence/security/arena-intelligence-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/arena-intelligence-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/arena-intelligence/security/arena-intelligence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arena-intelligence-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arena.ai
- group: commercial
  href: https://artifacts.apis.io/arena-intelligence/terms/arena-intelligence-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arena-intelligence-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arena-intelligence/privacy/arena-intelligence-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arena-intelligence-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arena-intelligence/eligibility/arena-intelligence-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arena-intelligence-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arena-intelligence/ai-preferences/arena-intelligence-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arena-intelligence-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/arena-intelligence/data-license/arena-intelligence-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arena-intelligence-data-license.yml
coverage:
  checked: '2026-09-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on discovered hosts.
  evidence:
  - status: 404
    url: https://api.arena-intelligence.com/openapi.json
  - status: 404
    url: https://arena-intelligence.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-25'
description: Arena Intelligence provides intelligence software for organizations involved in policy advocacy, campaign management, and government affairs. Their platform offers modular solutions across six arenas—Congress, Campaign, State, Advocacy, Affairs, and Communications—designed to streamline briefing, messaging, and legislative tracking for congressional offices, campaign teams, state legislators, advocacy groups, and government affairs professionals.
image: https://arena-intelligence.com/opengraph-image?b1acbf89a3508892
layout: provider
modified: '2026-10-06'
name: Arena Intelligence
nav: Providers
network: true
overview: 'Arena Intelligence is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Policy, Advocacy, Campaign, and Government.


  Arena Intelligence''s developer surface includes support, signup flow, engineering blog, and 19 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.45
      facet: regulatory
      mean: 13.3
      score: 23.0
      weight: 0.15
    base: 19.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.98
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.9
    operational_transparency: 28.6
  previous_composite: 21.0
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
screenshot: https://apis.io/screenshots/arena-intelligence/arena-intelligence-2026-10-11T100220.png
security:
- kind: domain-security
  name: Arena Intelligence Domain Security
  slug: arena-intelligence-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Arena Intelligence Vulnerability Disclosure
  slug: arena-intelligence-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: arena-intelligence
tags:
- Company
- Policy
- Advocacy
- Campaign
- Government
website: https://arena.ai
---
