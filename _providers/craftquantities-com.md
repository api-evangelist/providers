---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 1
  name: Craft Quantities Agentic Access
  operation_count: 56
  slug: craftquantities-com-agentic-access
  summary_line: 56 operations · 33 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Free static JSON files (CC BY 4.0, no key) describing every calculator input, bound, unit and test vector, plus takeoffs, standards, glossary and corrections ledger.
  name: Craft Quantities Static Data API
  slug: craft-quantities-static-data-api
- baseURL: https://api.craftquantities.com/v1
  baseurl_source: declared
  description: Many calculations in one request, a project changed through its state token, a list grouped by MasterFormat division, and permanent ids.
  name: Craft Quantities Agent tools API
  slug: craftquantities-com-agent-tools-api
- baseURL: https://api.craftquantities.com/v1
  baseurl_source: declared
  conformant_ops: 1
  description: 'The Construction Quantities Benchmark: the calculators'' test vectors as questions in both unit systems, with their answers, CC BY 4.0.'
  name: Craft Quantities Benchmark API
  slug: craftquantities-com-benchmark-api
- baseURL: https://api.craftquantities.com/v1
  baseurl_source: declared
  conformant_ops: 4
  description: 'One calculator: what it asks, its answer in both systems, its sources and a link to its page.'
  name: Craft Quantities Calculators API
  slug: craftquantities-com-calculators-api
- baseURL: https://api.craftquantities.com/v1
  baseurl_source: declared
  description: 'Corner trim on the reader''s saw, a room''s trim plan, the scribe template and the other full-size templates, a panel or worktop fitted to walls that are not square, and the mitre saw chart: cutting geo'
  name: Craft Quantities Cutting API
  slug: craftquantities-com-cutting-api
- baseURL: https://api.craftquantities.com/v1
  baseurl_source: declared
  description: Faults by symptom, the documents each market uses, and trade words across markets.
  name: Craft Quantities Diagnoses and documents API
  slug: craftquantities-com-diagnoses-and-documents-api
- baseURL: https://api.craftquantities.com/v1
  baseurl_source: declared
  description: Find a calculator, takeoff or worked example by what the job is.
  name: Craft Quantities Discovery API
  slug: craftquantities-com-discovery-api
- baseURL: https://api.craftquantities.com/v1
  baseurl_source: declared
  conformant_ops: 1
  description: 'The House Estimator and the Construction Canvas: a drawn house and everything it is built from, a sketch measured from its points, a drawing as DXF and SVG, and a reinforcement layout.'
  name: Craft Quantities House and canvas API
  slug: craftquantities-com-house-and-canvas-api
- baseURL: https://api.craftquantities.com/v1
  baseurl_source: declared
  description: 'The room-by-room planner: one space, or several and a roof.'
  name: Craft Quantities Planner API
  slug: craftquantities-com-planner-api
- baseURL: https://api.craftquantities.com/v1
  baseurl_source: declared
  description: A My Project file the reader restores on the site. Nothing is stored.
  name: Craft Quantities Project files API
  slug: craftquantities-com-project-files-api
- baseURL: https://api.craftquantities.com/v1
  baseurl_source: declared
  description: A contractor's quote read against the job; the reader's own quote turned into a project.
  name: Craft Quantities Quotes API
  slug: craftquantities-com-quotes-api
- baseURL: https://api.craftquantities.com/v1
  baseurl_source: declared
  description: What the material the reader already has will cover, as the site's Solve Backwards pages work it.
  name: Craft Quantities Solve backwards API
  slug: craftquantities-com-solve-backwards-api
- baseURL: https://api.craftquantities.com/v1
  baseurl_source: declared
  description: A whole job worked row by row, as its takeoff page works it.
  name: Craft Quantities Takeoffs API
  slug: craftquantities-com-takeoffs-api
- baseURL: https://api.craftquantities.com/v1
  baseurl_source: declared
  description: Conversions by the exact factors the calculators use.
  name: Craft Quantities Units API
  slug: craftquantities-com-units-api
- baseURL: https://api.craftquantities.com/v1
  baseurl_source: declared
  description: The site's published examples, re-run now against their pinned figures.
  name: Craft Quantities Worked examples API
  slug: craftquantities-com-worked-examples-api
artifact_total: 29
common:
- group: other
  href: https://artifacts.apis.io/craftquantities-com/capabilities/craftquantities-com-capability-edges.yml
  title: Craft Quantities Business Capability Map
  type: CapabilityMap
  url: capabilities/craftquantities-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/craftquantities-com/agentic-access/craftquantities-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/craftquantities-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/craftquantities-com/rate-limits/craftquantities-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/craftquantities-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/craftquantities-com/plans/craftquantities-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/craftquantities-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/craftquantities-com/rules/craftquantities-com-rules.yml
  title: ''
  type: Spectral
  url: rules/craftquantities-com-rules.yml
- group: design
  href: https://artifacts.apis.io/craftquantities-com/vocabulary/craftquantities-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/craftquantities-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/craftquantities-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/craftquantities-com/components/craftquantities-com-components.yml
  title: ''
  type: Components
  url: components/craftquantities-com-components.yml
- group: operate
  href: https://artifacts.apis.io/craftquantities-com/changelog/craftquantities-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/craftquantities-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/craftquantities-com/conventions/craftquantities-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/craftquantities-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/craftquantities-com/security/craftquantities-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/craftquantities-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/craftquantities-com/authentication/craftquantities-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/craftquantities-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/craftquantities-com/lifecycle/craftquantities-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/craftquantities-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/craftquantities-com/lifecycle/craftquantities-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/craftquantities-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/craftquantities-com/errors/craftquantities-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/craftquantities-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/craftquantities-com/conformance/craftquantities-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/craftquantities-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/craftquantities-com/overlays/craftquantities-com-engine-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/craftquantities-com-engine-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/craftquantities-com/llms/craftquantities-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/craftquantities-com-llms.txt
- group: other
  href: https://artifacts.apis.io/craftquantities-com/a2a/craftquantities-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/craftquantities-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/craftquantities-com/mcp/craftquantities-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/craftquantities-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/craftquantities-com/mcp/craftquantities-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/craftquantities-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/craftquantities-com/well-known/craftquantities-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/craftquantities-com-security.txt
- group: agent
  href: https://artifacts.apis.io/craftquantities-com/well-known/craftquantities-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/craftquantities-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/craftquantities-com/hosts/craftquantities-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/craftquantities-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/craftquantities-com/vendors/craftquantities-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/craftquantities-com-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://craftquantities.com/
- group: auth
  href: https://artifacts.apis.io/craftquantities-com/security/craftquantities-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/craftquantities-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/craftquantities-com/security/craftquantities-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/craftquantities-com-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://craftquantities.com/api/
- group: docs
  title: ''
  type: Documentation
  url: https://craftquantities.com/api/
- group: operate
  title: ''
  type: Support
  url: https://craftquantities.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://craftquantities.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://craftquantities.com/privacy-policy/
- group: agent
  title: ''
  type: LLMs
  url: https://craftquantities.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/craftquantities-com/terms/craftquantities-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/craftquantities-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/craftquantities-com/privacy/craftquantities-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/craftquantities-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/craftquantities-com/eligibility/craftquantities-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/craftquantities-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/craftquantities-com/ai-preferences/craftquantities-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/craftquantities-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/craftquantities-com/data-license/craftquantities-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/craftquantities-com-data-license.yml
created: '2026-11-04'
description: Craft Quantities (craftquantities.com) publishes 1,165 construction calculators that show the formula and cited standard (ACI, IRC, NEC, IPC, ASHRAE, Eurocode, AS/NZS, BS) behind every number, along with trade guides, reference tables, job takeoffs and a workspace that exports a priced bill of materials. Its calculator data is offered as free static JSON under CC BY 4.0 with no key, quota or rate limit, and the same calculators are computed on request through an executable API at api.craftquantities.com/v1 and an MCP server for AI assistants.
image: https://craftquantities.com/og/default.png
json_schemas:
- name: CalculateResult
  property_count: 12
  slug: craftquantities-com-calculate-result
layout: provider
mcp_servers:
- description: Remote MCP server at api.craftquantities.com; 56 tools listed.
  name: Craft Quantities MCP server
  slug: com-craftquantities-engine
modified: '2026-11-04'
name: Craft Quantities
nav: Providers
network: true
overview: 'Craft Quantities publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Agent tools API, Benchmark API, Calculators API, and 12 more. Tagged areas include Company, Construction, Calculators, Estimating, and Building Materials.


  The Craft Quantities catalog on APIs.io includes 1 Spectral governance ruleset.


  Craft Quantities'' developer surface includes changelog, authentication, documentation, support, and 35 more developer resources.'
plans:
- name: Craft Quantities Plans Pricing
  plan_count: 1
  slug: craftquantities-com-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 3
  name: Craft Quantities Rate Limits
  slug: craftquantities-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Craft Quantities API Rules
  rule_count: 51
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 2
  slug: craftquantities-com-rules
score:
  band: developing
  composite: 53.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.64
      facet: regulatory
      mean: 13.3
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.39
  coverage:
    artifact_dirs: 34
    catalog_earned: 68.2
    catalog_earned_first_party: 20.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 55.4
    developer_ergonomics: 36.6
    discoverability: 85.0
    operational_transparency: 59.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Craft Quantities Authentication
  slug: craftquantities-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Craft Quantities Domain Security
  slug: craftquantities-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Craft Quantities Vulnerability Disclosure
  slug: craftquantities-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: check-and-level-quotes
  slug: craftquantities-com-check-and-level-quotes
  url: https://artifacts.apis.io/craftquantities-com/skills/craftquantities-com-check-and-level-quotes.md
- name: estimate-a-house
  slug: craftquantities-com-estimate-a-house
  url: https://artifacts.apis.io/craftquantities-com/skills/craftquantities-com-estimate-a-house.md
- name: find-and-run-calculator
  slug: craftquantities-com-find-and-run-calculator
  url: https://artifacts.apis.io/craftquantities-com/skills/craftquantities-com-find-and-run-calculator.md
- name: plan-a-room
  slug: craftquantities-com-plan-a-room
  url: https://artifacts.apis.io/craftquantities-com/skills/craftquantities-com-plan-a-room.md
- name: run-whole-job-takeoff
  slug: craftquantities-com-run-whole-job-takeoff
  url: https://artifacts.apis.io/craftquantities-com/skills/craftquantities-com-run-whole-job-takeoff.md
slug: craftquantities-com
tags:
- Company
- Construction
- Calculators
- Estimating
- Building Materials
- Open Data
- MCP
website: https://craftquantities.com/
---
