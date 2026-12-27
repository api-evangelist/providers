---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 30.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Planomy Tax Data Agentic Access
  operation_count: 2
  slug: planomy-tax-data-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://planomy.net
  baseurl_source: spec
  conformant_ops: 1
  description: Dated, source-attributed US tax and retirement figures.
  name: Planomy Tax Data Tax Data API
  slug: planomy-tax-data-tax-data-api
artifact_total: 13
collections:
- collection_type: open
  name: Planomy JSON Tax Data API
  slug: open-planomy-tax-data-tax-data-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://planomy.net/feed.xml
- group: other
  href: https://artifacts.apis.io/planomy-tax-data/overlays/planomy-tax-data-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/planomy-tax-data-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/planomy-tax-data/agentic-access/planomy-tax-data-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/planomy-tax-data-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/planomy-tax-data/security/planomy-tax-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/planomy-tax-data-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://planomy.net/
- group: operate
  title: ''
  type: Support
  url: mailto:support@planomy.net
- group: commercial
  title: ''
  type: Pricing
  url: https://planomy.net/pricing
- group: start
  title: ''
  type: SignUp
  url: https://planomy.net/app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://planomy.net/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://planomy.net/legal/privacy
- group: auth
  href: https://artifacts.apis.io/planomy-tax-data/authentication/planomy-tax-data-authentication.yml
  title: ''
  type: Authentication
  url: authentication/planomy-tax-data-authentication.yml
- group: design
  href: https://artifacts.apis.io/planomy-tax-data/conventions/planomy-tax-data-conventions.yml
  title: ''
  type: Conventions
  url: conventions/planomy-tax-data-conventions.yml
- group: design
  href: https://artifacts.apis.io/planomy-tax-data/errors/planomy-tax-data-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/planomy-tax-data-problem-types.yml
- group: design
  href: https://artifacts.apis.io/planomy-tax-data/lifecycle/planomy-tax-data-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/planomy-tax-data-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/planomy-tax-data/conformance/planomy-tax-data-conformance.yml
  title: ''
  type: Conformance
  url: conformance/planomy-tax-data-conformance.yml
- group: design
  href: https://artifacts.apis.io/planomy-tax-data/data-model/planomy-tax-data-data-model.yml
  title: ''
  type: DataModel
  url: data-model/planomy-tax-data-data-model.yml
- group: design
  href: https://artifacts.apis.io/planomy-tax-data/vocabulary/planomy-tax-data-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/planomy-tax-data-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/planomy-tax-data/plans/planomy-tax-data-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/planomy-tax-data-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/planomy-tax-data/components/planomy-tax-data-components.yml
  title: ''
  type: Components
  url: components/planomy-tax-data-components.yml
- group: agent
  href: https://artifacts.apis.io/planomy-tax-data/mcp/planomy-tax-data-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/planomy-tax-data-mcp.yml
- group: agent
  href: https://artifacts.apis.io/planomy-tax-data/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/planomy-tax-data/terms/planomy-tax-data-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/planomy-tax-data-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/planomy-tax-data/privacy/planomy-tax-data-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/planomy-tax-data-privacy-policy.yml
created: '2026-07-28'
description: 'A free, keyless open-data JSON API publishing the 2026 US retirement and tax figures that drive the Planomy local-first personal-finance planner: federal income-tax brackets and the standard deduction, FICA rates and the Social Security wage base, the COLA and retirement earnings test, Medicare Part A/B/D premiums and deductibles with the full IRMAA tier tables, contribution limits for employer plans, IRA, SIMPLE, HSA, HDHP and health FSA, Roth and traditional-IRA phase-outs, Saver''s Credit thresholds, RMD applicable ages, and a set of state income-tax presets. Two static JSON endpoints — a year manifest and one document per tax year — served from a Cloudflare CDN with no key, no sign-up and no quota. Its distinguishing feature is provenance: every section carries a source key that resolves to a named IRS, SSA, CMS or Federal Register document with the date it was last verified, so any single figure can be cited back to the government publication it came from.'
examples:
- key_count: 16
  name: Planomy Tax Data 2026
  slug: planomy-tax-data-2026
- key_count: 6
  name: Planomy Tax Data Index
  slug: planomy-tax-data-index
image: https://planomy.net/og/og-home.png
json_schemas:
- name: Planomy Tax Data Index
  property_count: 6
  slug: planomy-tax-data-index
- name: Planomy Tax Year Dataset
  property_count: 16
  slug: planomy-tax-data-tax-year-dataset
layout: provider
modified: '2026-10-06'
name: Planomy Tax Data
nav: Providers
network: true
overview: 'Planomy Tax Data publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Tax Data API. Tagged areas include Tax, Finance, Open Data, Retirement, and Government.


  The Planomy Tax Data catalog on APIs.io includes 1 Spectral governance ruleset.


  Planomy Tax Data''s developer surface includes support, pricing, signup flow, authentication, and 19 more developer resources.'
plans:
- name: Planomy Tax Data Plans Pricing
  plan_count: 5
  slug: planomy-tax-data-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Planomy Tax Data API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: planomy-tax-data-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 13.3
      score: 18.7
      weight: 0.15
    base: 35.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.01
  coverage:
    artifact_dirs: 29
    catalog_earned: 52.3
    catalog_earned_first_party: 12.0
    catalog_gap: 62.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 20.9
    developer_ergonomics: 34.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 36.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/planomy-tax-data/planomy-tax-data-2026-09-02T151417.png
security:
- kind: authentication
  name: Planomy Tax Data Authentication
  slug: planomy-tax-data-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Planomy Tax Data Domain Security
  slug: planomy-tax-data-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: Cite a tax figure back to its federal source
  slug: planomy-tax-data-cite-a-tax-figure
  url: https://artifacts.apis.io/planomy-tax-data/skills/planomy-tax-data-cite-a-tax-figure.md
- name: Fetch the current US tax and retirement figures
  slug: planomy-tax-data-fetch-current-figures
  url: https://artifacts.apis.io/planomy-tax-data/skills/planomy-tax-data-fetch-current-figures.md
slug: planomy-tax-data
tags:
- Tax
- Finance
- Open Data
- Retirement
- Government
- Personal Finance
- IRS
- Social Security
- Medicare
- JSON
website: https://planomy.net/
---
