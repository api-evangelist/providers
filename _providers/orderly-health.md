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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Orderly Health Agentic Access
  operation_count: 1
  slug: orderly-health-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://api.orderlyhealth.com
  baseurl_source: declared
  description: The Look Up Practitioners API from Orderly Health — 1 operation(s) for look up practitioners.
  name: Orderly Health Look Up Practitioners API
  slug: orderly-health-look-up-practitioners-api
artifact_total: 7
collections:
- collection_type: open
  name: Orderly Provider Directory Look Up Practitioners API
  slug: open-orderly-health-look-up-practitioners-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://orderlyhealth.com/feed/
- group: other
  href: https://artifacts.apis.io/orderly-health/overlays/orderly-health-provider-directory-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/orderly-health-provider-directory-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/orderly-health/security/orderly-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orderly-health-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/orderly-health/agentic-access/orderly-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/orderly-health-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/orderly-health/authentication/orderly-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orderly-health-authentication.yml
- group: design
  href: https://artifacts.apis.io/orderly-health/conventions/orderly-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/orderly-health-conventions.yml
- group: agent
  href: https://artifacts.apis.io/orderly-health/mcp/orderly-health-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/orderly-health-mcp.yml
- group: agent
  href: https://artifacts.apis.io/orderly-health/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/orderly-health/lifecycle/orderly-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/orderly-health-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/orderly-health/conformance/orderly-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/orderly-health-conformance.yml
- group: start
  href: https://artifacts.apis.io/orderly-health/sandbox/orderly-health-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/orderly-health-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/orderly-health/llms/orderly-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orderly-health-llms.txt
- group: operate
  href: https://artifacts.apis.io/orderly-health/changelog/orderly-health-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/orderly-health-changelog.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://orderlyapi.readme.io/
- group: docs
  title: ''
  type: Documentation
  url: https://orderlyapi.readme.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://orderlyapi.readme.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://orderlyapi.readme.io/docs/setting-up-to-use-the-orderly-api
- group: operate
  title: ''
  type: ChangeLog
  url: https://orderlyapi.readme.io/changelog
- group: company
  title: ''
  type: Blog
  url: https://orderlyhealth.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/orderlyhealth
- group: start
  title: ''
  type: SignUp
  url: https://app.orderlyhealth.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://orderlyhealth.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orderlyhealth.com/privacy-policy/
- group: company
  title: ''
  type: Website
  url: https://orderlyhealth.com
created: '2026-07-17'
description: Orderly Health is a Denver, Colorado healthcare data company that keeps provider directories accurate and usable. Founded in 2015, its API-first platform uses machine learning and AI to automatically identify and repair inaccuracies in healthcare provider data for providers, payers, and health-technology companies. Its products include the Orderly Provider Directory (6.4M+ practitioner profiles), a Roster Automation Suite that normalizes and validates rosters in seconds, and Data Updates that deliver traceable, field-level corrections. The public Orderly Provider Directory API lets developers search practitioners by NPI, name, location, specialty, care category, accepted insurance, and DEA number, returning per-field confidence scores and source attribution. Orderly Health was acquired by First Choice Health.
image: https://files.readme.io/e494480-small-Orderly_Logo_4cMrk_NavyText.png
layout: provider
modified: '2026-10-06'
name: Orderly Health
nav: Providers
network: true
overview: 'Orderly Health publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Look Up Practitioners API. Tagged areas include Company, Healthcare, Provider Data, Provider Directory, and Health Data.


  The Orderly Health catalog on APIs.io includes 1 Spectral governance ruleset.


  Orderly Health''s developer surface includes authentication, sandbox, changelog, documentation, API reference, getting-started guide, engineering blog, and 17 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Orderly Health API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: orderly-health-rules
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 12.1
      score: 15.9
      weight: 0.15
    base: 39.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.39
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 57.3
    developer_ergonomics: 50.6
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 40.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/orderly-health/orderly-health-2026-08-07T190912.png
security:
- kind: authentication
  name: Orderly Health Authentication
  slug: orderly-health-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Orderly Health Domain Security
  slug: orderly-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: Search the Orderly Provider Directory
  slug: orderly-health-search-practitioners
  url: https://artifacts.apis.io/orderly-health/skills/orderly-health-search-practitioners.md
slug: orderly-health
tags:
- Company
- Healthcare
- Provider Data
- Provider Directory
- Health Data
- Machine Learning
- Data Quality
- Interoperability
website: https://orderlyhealth.com
---
