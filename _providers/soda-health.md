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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://docs.evermoreoutcomes.com
  baseurl_source: declared
  description: The docs API from Soda Health — 10 operation(s) for docs.
  name: Soda Health Docs API
  slug: soda-health-docs-api
- baseURL: https://docs.evermoreoutcomes.com
  baseurl_source: declared
  description: The docs-auth API from Soda Health — 2 operation(s) for docs-auth.
  name: Soda Health Docs Auth API
  slug: soda-health-docs-auth-api
- baseURL: https://docs.evermoreoutcomes.com
  baseurl_source: declared
  description: The Evermore Docs Portal API from Soda Health — 1 operation(s) for evermore docs portal.
  name: Soda Health Evermore Docs Portal API
  slug: soda-health-evermore-docs-portal-api
- baseURL: https://docs.evermoreoutcomes.com
  baseurl_source: declared
  description: The health API from Soda Health — 3 operation(s) for health.
  name: Soda Health API
  slug: soda-health-health-api
artifact_total: 13
collections:
- collection_type: open
  name: Evermore Portal docs API
  slug: open-soda-health-docs-api
- collection_type: open
  name: Evermore Portal docs docs-auth API
  slug: open-soda-health-docs-auth-api
- collection_type: open
  name: Evermore Portal docs Evermore Docs Portal API
  slug: open-soda-health-evermore-docs-portal-api
- collection_type: open
  name: Evermore Portal docs health API
  slug: open-soda-health-health-api
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.evermoreoutcomes.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.evermoreoutcomes.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.evermoreoutcomes.com/api/openapi.json
- group: auth
  href: https://artifacts.apis.io/soda-health/authentication/soda-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/soda-health-authentication.yml
- group: auth
  href: https://artifacts.apis.io/soda-health/security/soda-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soda-health-domain-security.yml
- group: design
  href: https://artifacts.apis.io/soda-health/errors/soda-health-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/soda-health-problem-types.yml
- group: design
  href: https://artifacts.apis.io/soda-health/conventions/soda-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/soda-health-conventions.yml
- group: design
  href: https://artifacts.apis.io/soda-health/data-model/soda-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/soda-health-data-model.yml
- group: agent
  href: https://artifacts.apis.io/soda-health/mcp/soda-health-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/soda-health-mcp.yml
- group: design
  href: https://artifacts.apis.io/soda-health/conformance/soda-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/soda-health-conformance.yml
- group: design
  href: https://artifacts.apis.io/soda-health/lifecycle/soda-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/soda-health-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/soda-health/overlays/soda-health-docs-portal-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/soda-health-docs-portal-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/soda-health/llms/soda-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/soda-health-llms.txt
- group: agent
  href: https://artifacts.apis.io/soda-health/skills/soda-health-browse-docs.md
  title: ''
  type: AgentSkill
  url: skills/soda-health-browse-docs.md
- group: agent
  href: https://artifacts.apis.io/soda-health/skills/soda-health-issue-magic-link.md
  title: ''
  type: AgentSkill
  url: skills/soda-health-issue-magic-link.md
created: '2026-07-17'
description: 'Soda Health is a healthcare benefits technology company that builds a benefits administration and "health wallet" platform for health plans, powering supplemental benefits for Medicare Advantage and Medicaid members such as over-the-counter (OTC), healthy food and grocery, and other flex/spending-card benefits. The company now operates as Evermore Outcomes — sodahealth.com redirects to evermoreoutcomes.com and the product documentation is branded "Evermore Product Documentation," while account and program references still carry the Soda Health name. The public developer surface found is the Evermore Docs Portal API (docs.evermoreoutcomes.com): a Confluence-backed, customer-facing documentation portal secured with magic-link tokens and OIDC single sign-on, scoped per customer program. The core benefits/wallet product APIs are gated behind that portal and are not publicly published. Soda Health was surfaced as a portfolio company of Lightspeed Venture Partners.'
image: https://docs.evermoreoutcomes.com/favicon-192.png
layout: provider
modified: '2026-09-16'
name: Soda Health
nav: Providers
network: true
overview: 'Soda Health publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Docs API, Docs Auth API, Evermore Docs Portal API, and 1 more. Tagged areas include Company, Healthcare, Health Benefits, Medicare Advantage, and Medicaid.


  The Soda Health catalog on APIs.io includes 1 Spectral governance ruleset.


  Soda Health''s developer surface includes documentation, API reference, authentication, and 12 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Soda Health API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: soda-health-rules
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 12.1
      score: 10.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.09
  coverage:
    artifact_dirs: 19
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 47.7
    developer_ergonomics: 13.4
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 23.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/soda-health/soda-health-2026-09-02T160055.png
security:
- kind: authentication
  name: Soda Health Authentication
  slug: soda-health-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Soda Health Domain Security
  slug: soda-health-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Browse Soda Health / Evermore product documentation
  slug: soda-health-browse-docs
  url: https://artifacts.apis.io/soda-health/skills/soda-health-browse-docs.md
- name: Issue a scoped Evermore docs magic link
  slug: soda-health-issue-magic-link
  url: https://artifacts.apis.io/soda-health/skills/soda-health-issue-magic-link.md
slug: soda-health
tags:
- Company
- Healthcare
- Health Benefits
- Medicare Advantage
- Medicaid
- Supplemental Benefits
- Benefits Administration
- Documentation Portal
website: https://docs.evermoreoutcomes.com/
---
