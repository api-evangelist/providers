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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 35.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 1
  name: Adaptyv Agentic Access
  operation_count: 43
  slug: adaptyv-agentic-access
  summary_line: 43 operations · 15 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://devs.adaptyvbio.com/
  baseurl_source: declared
  description: 'Experiments are the core resource for submitting protein sequences to Adaptyv''s characterization services. ## Lifecycle Experiments progress through these stages: 1. **Draft** — Initial state for desi'
  name: Adaptyv Experiments API
  slug: adaptyv-experiments-api
- baseURL: https://devs.adaptyvbio.com/
  baseurl_source: declared
  description: Use this endpoint to give us feedback, report bugs that are not already caught by our observability or request features (or have your agents do it).
  name: Adaptyv Feedback API
  slug: adaptyv-feedback-api
- baseURL: https://devs.adaptyvbio.com/
  baseurl_source: declared
  description: Programmatic discovery and health probes. Anonymous-eligible liveness and database connectivity probes; admin-only assay-type catalog (internal builds).
  name: Adaptyv Info API
  slug: adaptyv-info-api
- baseURL: https://devs.adaptyvbio.com/
  baseurl_source: declared
  description: Invoice listing for organization billing history. Read-only access to invoices generated from accepted Stripe quotes, mirrored locally with org context, currency, and status.
  name: Adaptyv Invoices API
  slug: adaptyv-invoices-api
- baseURL: https://devs.adaptyvbio.com/
  baseurl_source: declared
  description: 'Stripe quote lifecycle: list, retrieve, confirm, and reject quotes for experiment pricing.'
  name: Adaptyv Quotes API
  slug: adaptyv-quotes-api
- baseURL: https://devs.adaptyvbio.com/
  baseurl_source: declared
  description: 'Results contain the characterization data from completed experiments. ## Result Availability Results appear when an experiment reaches the **Done** status. Some experiment types provide partial result'
  name: Adaptyv Results API
  slug: adaptyv-results-api
- baseURL: https://devs.adaptyvbio.com/
  baseurl_source: declared
  description: 'Sequences provide read-only access to protein sequences submitted across experiments. ## Sequence Format Sequences are amino acid strings in standard single-letter IUPAC format (e.g., `MKTLLLTLLV...`)'
  name: Adaptyv Sequences API
  slug: adaptyv-sequences-api
- baseURL: https://devs.adaptyvbio.com/
  baseurl_source: declared
  description: 'Targets represent the molecules your samples will be tested against in binding experiments (affinity and screening). ## Target Catalog Adaptyv maintains a catalog of pre-validated target proteins with'
  name: Adaptyv Targets API
  slug: adaptyv-targets-api
- baseURL: https://devs.adaptyvbio.com/
  baseurl_source: declared
  description: 'Create restricted versions of your API token for delegation to team members or automated systems. ## Token Attenuation Attenuation **reduces** the permissions of your token—it cannot grant additional '
  name: Adaptyv Tokens API
  slug: adaptyv-tokens-api
- baseURL: https://devs.adaptyvbio.com/
  baseurl_source: declared
  description: Real-time feed of experiment status changes, progress notifications, and operational alerts. Supports cursor-based pagination for efficient polling.
  name: Adaptyv Updates API
  slug: adaptyv-updates-api
- baseURL: https://devs.adaptyvbio.com/
  baseurl_source: declared
  description: Register an HTTPS endpoint that receives signed push notifications for the experiments in your organization that have not registered a webhook of their own. Each delivery carries an X-Adaptyv-Signatur
  name: Adaptyv Webhooks API
  slug: adaptyv-webhooks-api
- baseURL: https://devs.adaptyvbio.com/
  baseurl_source: declared
  description: 'Identify yourself: the organizations your token can access (with the active one marked), your user id, the permissions your token grants, and its expiry.'
  name: Adaptyv Whoami API
  slug: adaptyv-whoami-api
artifact_total: 28
common:
- group: other
  href: https://artifacts.apis.io/adaptyv/capabilities/adaptyv-capability-edges.yml
  title: Adaptyv Business Capability Map
  type: CapabilityMap
  url: capabilities/adaptyv-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/adaptyv/agentic-access/adaptyv-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/adaptyv-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/adaptyv/rules/adaptyv-rules.yml
  title: ''
  type: Spectral
  url: rules/adaptyv-rules.yml
- group: design
  href: https://artifacts.apis.io/adaptyv/json-ld/adaptyv-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/adaptyv-context.jsonld
- group: design
  href: https://artifacts.apis.io/adaptyv/vocabulary/adaptyv-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/adaptyv-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/adaptyv/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/adaptyv/data-model/adaptyv-data-model.yml
  title: ''
  type: DataModel
  url: data-model/adaptyv-data-model.yml
- group: auth
  href: https://artifacts.apis.io/adaptyv/security/adaptyv-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/adaptyv-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/adaptyv/errors/adaptyv-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/adaptyv-problem-types.yml
- group: design
  href: https://artifacts.apis.io/adaptyv/conformance/adaptyv-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adaptyv-conformance.yml
- group: agent
  href: https://artifacts.apis.io/adaptyv/llms/adaptyv-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adaptyv-llms.txt
- group: auth
  href: https://artifacts.apis.io/adaptyv/well-known/adaptyv-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/adaptyv-security.txt
- group: auth
  href: https://artifacts.apis.io/adaptyv/well-known/adaptyv-adaptyvbio-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/adaptyv-adaptyvbio-security.txt
- group: agent
  href: https://artifacts.apis.io/adaptyv/well-known/adaptyv-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adaptyv-well-known.yml
- group: other
  href: https://artifacts.apis.io/adaptyv/hosts/adaptyv-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adaptyv-hosts.yml
- group: other
  href: https://artifacts.apis.io/adaptyv/vendors/adaptyv-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adaptyv-vendors.yml
- group: build
  href: https://artifacts.apis.io/adaptyv/packages/adaptyv-packages.yml
  title: ''
  type: SDKs
  url: packages/adaptyv-packages.yml
- group: build
  href: https://artifacts.apis.io/adaptyv/packages/adaptyv-packages.yml
  title: ''
  type: Packages
  url: packages/adaptyv-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.adaptyvbio.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.adaptyvbio.com/privacy
- group: other
  title: ''
  type: Leadership
  url: https://www.adaptyvbio.com/team
- group: company
  title: ''
  type: Blog
  url: https://www.adaptyvbio.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.adaptyvbio.com/docs/getting-started/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://docs.adaptyvbio.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.adaptyvbio.com/api-reference/api-introduction
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/adaptyvbio
- group: auth
  href: https://artifacts.apis.io/adaptyv/authentication/adaptyv-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adaptyv-authentication.yml
- group: auth
  href: https://artifacts.apis.io/adaptyv/security/adaptyv-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/adaptyv-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/adaptyv/security/adaptyv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adaptyv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.adaptyvbio.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/adaptyvbio/protein-design-skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://adaptyvbio.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.adaptyvbio.com/.well-known/agent-skills/index.json
created: '2026-12-06'
description: Adaptyv builds an automated laboratory platform that generates high‑quality experimental data for AI‑driven protein design. Their service delivers rapid protein‑engineering cycles—producing data in as little as three days with Adaptyv Prime—enabling researchers to iterate quickly and accelerate biotech breakthroughs. The platform offers clean, reproducible data, comprehensive APIs, and a secure cloud environment for scalable experiments.
image: https://adaptyvbio.com/opengraph-image?40bd2d95adc2d319
json_schemas:
- name: CreateExpRequest
  property_count: 7
  slug: adaptyv-create-exp-request
- name: ExpInfo
  property_count: 12
  slug: adaptyv-exp-info
- name: ModifyExpRequest
  property_count: 8
  slug: adaptyv-modify-exp-request
- name: PayInvoiceResponse
  property_count: 5
  slug: adaptyv-pay-invoice-response
- name: QuoteInfo
  property_count: 16
  slug: adaptyv-quote-info
- name: TargetDetails
  property_count: 15
  slug: adaptyv-target-details
jsonld:
- class_count: 82
  name: Adaptyv Context
  property_count: 216
  slug: adaptyv-context
layout: provider
modified: '2026-12-06'
name: Adaptyv
nav: Providers
network: true
overview: 'Adaptyv publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Experiments API, Feedback API, Info API, and 9 more. Tagged areas include Company, Biotechnology, Artificial Intelligence, Protein Design, and Automation.


  The Adaptyv catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Adaptyv''s developer surface includes engineering blog, getting-started guide, documentation, API reference, authentication, and 28 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Adaptyv API Rules
  rule_count: 60
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 17
  slug: adaptyv-rules
score:
  band: developing
  composite: 46.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.51
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 74.3
    developer_ergonomics: 50.6
    discoverability: 85.7
    operational_transparency: 14.3
  previous_composite: 46.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/adaptyv/adaptyv-2026-12-08T091209.png
security:
- kind: authentication
  name: Adaptyv Authentication
  slug: adaptyv-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Adaptyv Domain Security
  slug: adaptyv-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Adaptyv Vulnerability Disclosure
  slug: adaptyv-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: adaptyv-list-and-view-targets
  slug: adaptyv-list-and-view-targets
  url: https://artifacts.apis.io/adaptyv/skills/adaptyv-list-and-view-targets.md
- name: adaptyv-pay-invoice
  slug: adaptyv-pay-invoice
  url: https://artifacts.apis.io/adaptyv/skills/adaptyv-pay-invoice.md
- name: adaptyv-process-quote
  slug: adaptyv-process-quote
  url: https://artifacts.apis.io/adaptyv/skills/adaptyv-process-quote.md
- name: adaptyv-sequence-management
  slug: adaptyv-sequence-management
  url: https://artifacts.apis.io/adaptyv/skills/adaptyv-sequence-management.md
slug: adaptyv
tags:
- Company
- Biotechnology
- Artificial Intelligence
- Protein Design
- Automation
website: https://www.adaptyvbio.com/
---
