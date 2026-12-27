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
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Updraft Agentic Access
  operation_count: 5
  slug: updraft-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- description: Updraft provides fintech services including loan calculators and open‑banking integration.
  name: Updraft API
  slug: updraft-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/updraft/agentic-access/updraft-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/updraft-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/updraft/rules/updraft-rules.yml
  title: ''
  type: Spectral
  url: rules/updraft-rules.yml
- group: design
  href: https://artifacts.apis.io/updraft/json-ld/updraft-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/updraft-context.jsonld
- group: design
  href: https://artifacts.apis.io/updraft/vocabulary/updraft-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/updraft-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/updraft/data-model/updraft-data-model.yml
  title: ''
  type: DataModel
  url: data-model/updraft-data-model.yml
- group: design
  href: https://artifacts.apis.io/updraft/errors/updraft-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/updraft-problem-types.yml
- group: design
  href: https://artifacts.apis.io/updraft/conformance/updraft-conformance.yml
  title: ''
  type: Conformance
  url: conformance/updraft-conformance.yml
- group: agent
  href: https://artifacts.apis.io/updraft/llms/updraft-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/updraft-llms.txt
- group: other
  href: https://artifacts.apis.io/updraft/a2a/updraft-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/updraft-a2a.yml
- group: auth
  href: https://artifacts.apis.io/updraft/well-known/updraft-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/updraft-help-security.txt
- group: agent
  href: https://artifacts.apis.io/updraft/well-known/updraft-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/updraft-well-known.yml
- group: other
  href: https://artifacts.apis.io/updraft/hosts/updraft-hosts.yml
  title: ''
  type: Hosts
  url: hosts/updraft-hosts.yml
- group: other
  href: https://artifacts.apis.io/updraft/vendors/updraft-vendors.yml
  title: ''
  type: Vendors
  url: vendors/updraft-vendors.yml
- group: auth
  href: https://artifacts.apis.io/updraft/security/updraft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/updraft-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://updraft.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.updraft.com/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.updraft.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.updraft.com/privacy/
coverage:
  checked: '2026-12-14'
  detail: The provider's site returns an OpenAPI file describing a generic WordPress REST API, not Updraft's own API.
  evidence:
  - status: 200
    url: https://updraft.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Updraft, trading as Fairscore Ltd, is a UK‑based fintech that helps consumers pay off credit‑card debt and manage finances through flexible loans and open‑banking integration. The service offers a loan calculator, budgeting tools, and a mobile app that provides credit scores and reports. Updraft is authorised by the Financial Conduct Authority (FCA) under firm reference numbers 810923 and 901096, acting as an agent of TrueLayer for regulated account information services. The company is headquartered at 20‑22 Wenlock Road, London, and focuses on transparent, low‑interest personal financing solutions.
image: https://www.updraft.com/wp-content/uploads/2025/01/favicon.png
jsonld:
- class_count: 4
  name: Updraft Context
  property_count: 14
  slug: updraft-context
layout: provider
modified: '2026-12-14'
name: Updraft
nav: Providers
network: true
overview: 'Updraft is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Personal Finance, Loans, and Open Banking.


  The Updraft catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Updraft''s developer surface includes documentation and 17 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Updraft API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: updraft-rules
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 20.4
      score: 17.7
      weight: 0.15
    base: 24.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.37
  coverage:
    artifact_dirs: 20
    catalog_earned: 45.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 18.3
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Updraft Domain Security
  slug: updraft-domain-security
  summary_line: TLSv1.3 · DMARC
slug: updraft
tags:
- Company
- Fintech
- Personal Finance
- Loans
- Open Banking
website: https://updraft.com
---
