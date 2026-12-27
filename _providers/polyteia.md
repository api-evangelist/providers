---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Polyteia Agentic Access
  operation_count: 1
  slug: polyteia-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://app.polyteia.com/api
  baseurl_source: declared
  description: The Organization API from Polyteia — 1 operation(s) for organization.
  name: Polyteia Organization API
  phrasing_intents:
  - id: invoke
    intent: Send an RPC command or query to the API
    question: How do I create an organization through the single RPC endpoint?
  phrasing_ops: 1
  slug: polyteia-organization-api
artifact_total: 15
collections:
- collection_type: open
  name: Polyteia Platform Dataset API
  slug: open-polyteia-dataset-api
- collection_type: open
  name: Polyteia Platform Dataset Organization API
  slug: open-polyteia-organization-api
- collection_type: open
  name: Polyteia Platform Dataset Solution API
  slug: open-polyteia-solution-api
- collection_type: open
  name: Polyteia Platform Dataset Workspace API
  slug: open-polyteia-workspace-api
common:
- group: commercial
  href: https://artifacts.apis.io/polyteia/plans/polyteia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/polyteia-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.polyteia.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.polyteia.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.polyteia.com/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.polyteia.com/api-docs/en/readme.md
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.polyteia.com/readme/erste-schritte.md
- group: auth
  href: https://artifacts.apis.io/polyteia/authentication/polyteia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/polyteia-authentication.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.polyteia.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.polyteia.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.polyteia.com/imprint
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.polyteia.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.polyteia.com/services/customer-support
- group: company
  title: ''
  type: Blog
  url: https://www.polyteia.com/about/news
- group: operate
  href: https://artifacts.apis.io/polyteia/changelog/polyteia-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/polyteia-changelog.yml
- group: agent
  href: https://artifacts.apis.io/polyteia/mcp/polyteia-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/polyteia-mcp.yml
- group: agent
  href: https://artifacts.apis.io/polyteia/llms/polyteia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/polyteia-llms.txt
- group: design
  href: https://artifacts.apis.io/polyteia/conventions/polyteia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/polyteia-conventions.yml
- group: design
  href: https://artifacts.apis.io/polyteia/errors/polyteia-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/polyteia-problem-types.yml
- group: design
  href: https://artifacts.apis.io/polyteia/data-model/polyteia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/polyteia-data-model.yml
- group: design
  href: https://artifacts.apis.io/polyteia/lifecycle/polyteia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/polyteia-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/polyteia/overlays/polyteia-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/polyteia-platform-overlay.yaml
- group: design
  href: https://artifacts.apis.io/polyteia/conformance/polyteia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/polyteia-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trustcenter.polyteia.com/
- group: auth
  href: https://artifacts.apis.io/polyteia/security/polyteia-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/polyteia-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/polyteia/security/polyteia-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/polyteia-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.polyteia.com/resources/data-security
- group: auth
  href: https://artifacts.apis.io/polyteia/security/polyteia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polyteia-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/polyteia/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/polyteia/agentic-access/polyteia-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/polyteia-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/polyteia/terms/polyteia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/polyteia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/polyteia/privacy/polyteia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/polyteia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/polyteia/compliance/polyteia-compliance.yml
  title: ''
  type: Attestations
  url: compliance/polyteia-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/polyteia/data-license/polyteia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/polyteia-data-license.yml
created: '2026-07-17'
description: Polyteia is a Berlin-based govtech company offering a data platform for the German and European public sector. It lets public administrations connect existing systems, harmonize fragmented data, and use it in AI-supported workflows for forms, case processing, statistical evaluation, and reporting. The platform ships pre-built Solutions for common public-sector use cases (social-service planning, budget controlling, crisis response, kindergarten demand forecasting) plus a no-code/low-code Studio. It serves 80+ government entities in Germany, including the states of Schleswig-Holstein and Saarland. The platform is fully driveable through an RPC-style API (command/query over a single POST endpoint) authenticated with Personal Access Keys, backed by a Trust Center and GDPR/BSI/C5 compliance. Founded by Faruk Tuncer, Taisia Antonova, and Lukas Rambold; backed by HV Capital and DvH Ventures.
finops:
- has_sources: true
  method: derived
  name: Polyteia Finops
  primary_unit: ''
  service_category: ''
  slug: polyteia-finops
  template: true
image: https://cdn.prod.website-files.com/64f07393c02984e046baf5f8/6833060d76c3b033ca002dff_Social%20Sharing.png
layout: provider
modified: '2026-07-20'
name: Polyteia
nav: Providers
network: true
overview: 'Polyteia publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Organization API. Tagged areas include Company, Ai Enterprise Software, GovTech, Public Sector, and Data Platform.


  The Polyteia catalog on APIs.io includes 1 Spectral governance ruleset.


  Polyteia''s developer surface includes documentation, API reference, getting-started guide, authentication, signup flow, pricing, support, and 26 more developer resources.'
plans:
- name: Polyteia Plans Pricing
  plan_count: 0
  slug: polyteia-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Polyteia API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: polyteia-rules
score:
  band: developing
  composite: 52.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.81
      facet: regulatory
      mean: 13.3
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.38
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 31.8
    contract_quality: 60.7
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 52.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/polyteia/polyteia-2026-08-17T081321.png
security:
- kind: authentication
  name: Polyteia Authentication
  slug: polyteia-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Polyteia Domain Security
  slug: polyteia-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Polyteia Vulnerability Disclosure
  slug: polyteia-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Polyteia Trust Center
  slug: polyteia-trust-center
  summary_line: GDPR, BSI IT-Grundschutz, BSI C5, ISO 27001 (in progress)
skill_count: 2
skills:
- name: Find and read a Polyteia dataset
  slug: polyteia-find-and-read-dataset
  url: https://artifacts.apis.io/polyteia/skills/polyteia-find-and-read-dataset.md
- name: Provision a Polyteia solution and load a dataset
  slug: polyteia-provision-solution-and-dataset
  url: https://artifacts.apis.io/polyteia/skills/polyteia-provision-solution-and-dataset.md
slug: polyteia
tags:
- Company
- Ai Enterprise Software
- GovTech
- Public Sector
- Data Platform
- Government
- Data Analytics
- Germany
- Business Intelligence
- No-Code
website: https://www.polyteia.com/
---
