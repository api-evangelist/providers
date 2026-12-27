---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Seal Agentic Access
  operation_count: 11
  slug: seal-agentic-access
  summary_line: 11 operations
api_count: 1
apis:
- description: Remote Model Context Protocol server (streamable HTTP, JSON-RPC 2.0, no authentication) from Seal exposing the same GxP regulatory datasets, calculators and the AI-native GxP architecture benchmark as
  name: Seal GxP MCP Server
  slug: seal-gxp-mcp
- description: Customer-facing v3 REST API of the Seal GxP platform, with a Python SDK and CLI named on the developer page; its documentation is served at platform.seal.run/docs behind a Seal account sign-in.
  name: Seal Platform v3 API
  slug: seal-platform-api
- baseURL: https://seal.run
  baseurl_source: declared
  description: The Eu Uk Gmp API from Seal, for eu uk gmp.
  name: Seal Eu Uk Gmp API
  slug: seal-eu-uk-gmp-api
- baseURL: https://seal.run
  baseurl_source: declared
  description: The Fda Crl API from Seal, for fda crl.
  name: Seal Fda Crl API
  slug: seal-fda-crl-api
- baseURL: https://seal.run
  baseurl_source: declared
  description: The Fda Dmf API from Seal, for fda dmf.
  name: Seal Fda Dmf API
  slug: seal-fda-dmf-api
- baseURL: https://seal.run
  baseurl_source: declared
  description: The Gxp API from Seal, for gxp.
  name: Seal Gxp API
  slug: seal-gxp-api
- baseURL: https://seal.run
  baseurl_source: declared
  description: The Md API from Seal, for md.
  name: Seal Md API
  slug: seal-md-api
- baseURL: https://seal.run
  baseurl_source: declared
  description: The Openfda 510k API from Seal, for openfda 510k.
  name: Seal Openfda 510k API
  slug: seal-openfda-510k-api
- baseURL: https://seal.run
  baseurl_source: declared
  description: The Openfda API from Seal, for openfda.
  name: Seal Openfda API
  slug: seal-openfda-api
- baseURL: https://seal.run
  baseurl_source: declared
  description: The Openfda Device Class API from Seal, for openfda device class.
  name: Seal Openfda Device Class API
  slug: seal-openfda-device-class-api
- baseURL: https://seal.run
  baseurl_source: declared
  description: The Openfda Establishments API from Seal, for openfda establishments.
  name: Seal Openfda Establishments API
  slug: seal-openfda-establishments-api
- baseURL: https://seal.run
  baseurl_source: declared
  description: The Openfda Maude API from Seal, for openfda maude.
  name: Seal Openfda Maude API
  slug: seal-openfda-maude-api
- baseURL: https://seal.run
  baseurl_source: declared
  description: The Openfda Pma API from Seal, for openfda pma.
  name: Seal Openfda Pma API
  slug: seal-openfda-pma-api
artifact_total: 24
common:
- group: company
  title: ''
  type: Newsroom
  url: https://seal.run/media/films/tour-batch.mp4
- group: agent
  href: https://artifacts.apis.io/seal/agentic-access/seal-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/seal-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/seal/plans/seal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seal-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/seal/rules/seal-rules.yml
  title: ''
  type: Spectral
  url: rules/seal-rules.yml
- group: agent
  href: https://artifacts.apis.io/seal/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/seal/conventions/seal-conventions.yml
  title: ''
  type: Conventions
  url: conventions/seal-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://seal.run/regulatory
- group: auth
  href: https://artifacts.apis.io/seal/security/seal-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/seal-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/seal/conformance/seal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seal-conformance.yml
- group: agent
  href: https://artifacts.apis.io/seal/llms/seal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seal-llms.txt
- group: other
  href: https://artifacts.apis.io/seal/a2a/seal-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/seal-a2a.yml
- group: build
  href: https://artifacts.apis.io/seal/mcp/seal-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/seal-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/seal/well-known/seal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/seal-security.txt
- group: auth
  href: https://artifacts.apis.io/seal/well-known/seal-platform-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/seal-platform-security.txt
- group: agent
  href: https://artifacts.apis.io/seal/well-known/seal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seal-well-known.yml
- group: other
  href: https://artifacts.apis.io/seal/hosts/seal-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/seal-hosts.yml
- group: build
  href: https://artifacts.apis.io/seal/integrations/seal-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/seal-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/seal/vendors/seal-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/seal-vendors.yml
- group: build
  href: https://artifacts.apis.io/seal/packages/seal-packages.yml
  title: ''
  type: SDKs
  url: packages/seal-packages.yml
- group: build
  href: https://artifacts.apis.io/seal/packages/seal-packages.yml
  title: ''
  type: Packages
  url: packages/seal-packages.yml
- group: company
  title: ''
  type: Website
  url: https://seal.run
- group: auth
  href: https://artifacts.apis.io/seal/security/seal-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/seal-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/seal/security/seal-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/seal-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/seal/security/seal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seal-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://seal.run/developers
- group: docs
  title: ''
  type: Documentation
  url: https://seal.run/agents
- group: docs
  title: ''
  type: APIReference
  url: https://seal.run/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://seal.run/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seal.run/legal/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://seal.run/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opvia
- group: company
  title: ''
  type: Blog
  url: https://seal.run/blog
- group: operate
  title: ''
  type: Support
  url: https://seal.run/contact
- group: build
  title: ''
  type: Integrations
  url: https://seal.run/integrations
- group: company
  title: ''
  type: Careers
  url: https://seal.run/careers
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://seal.run/legal/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://seal.run/security.md
created: '2026-12-23'
description: 'Seal (the trading name of Opvia Ltd, UK company 12050268, formerly Opvia) is an AI-native GxP platform for pharma, biotech and medical device teams: eQMS, eBR/MES, serialized eDHR, QC LIMS, ELN, validation, CMMS and EHS on one versioned ontology, with the Neil AI agent for batch record review, CoA checks, deviations and CAPAs under human sign-off. Alongside the customer platform (whose v3 REST API documentation sits behind sign-in at platform.seal.run), Seal publishes a free, zero-authentication public GxP API: a REST JSON API described by an OpenAPI 3.1 document, a remote Model Context Protocol server, an A2A agent card and Markdown-for-Agents page rendering, exposing FDA Form 483 citations, warning letters, recalls, 510(k), PMA, MAUDE, Orange and Purple Book, drug master file, complete response letter and EU/UK GMP inspection data plus GxP calculators.'
image: https://seal.run/og-image.webp?gxp-operations-v11
layout: provider
mcp_servers:
- description: Remote MCP server at seal.run over streamable HTTP; 38 tools listed.
  name: Seal MCP Server
  slug: seal-gxp
modified: '2026-12-23'
name: Seal
nav: Providers
network: true
overview: 'Seal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Eu Uk Gmp API, Fda Crl API, Fda Dmf API, and 10 more. Tagged areas include Company, GxP, Life Sciences, Quality Management, and Regulatory Compliance.


  The Seal catalog on APIs.io includes 1 Spectral governance ruleset.


  Seal''s developer surface includes documentation, API reference, pricing, engineering blog, support, and 32 more developer resources.'
plans:
- name: Seal Plans Pricing
  plan_count: 3
  slug: seal-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Seal Rate Limits
  slug: seal-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Seal API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: seal-rules
score:
  band: developing
  composite: 48.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.28
      facet: regulatory
      mean: 12.1
      score: 27.3
      weight: 0.15
    base: 45.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.22
  coverage:
    artifact_dirs: 19
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 47.4
    developer_ergonomics: 41.3
    discoverability: 86.7
    operational_transparency: 14.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 27.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Seal Domain Security
  slug: seal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Seal Vulnerability Disclosure
  slug: seal-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Seal Trust Center
  slug: seal-trust-center
  summary_line: SOC 2
skill_count: 3
skills:
- name: seal-fda-483-readiness
  slug: seal-fda-483-readiness
  url: https://artifacts.apis.io/seal/skills/seal-fda-483-readiness.md
- name: seal-fda-510k-predicate-research
  slug: seal-fda-510k-predicate-research
  url: https://artifacts.apis.io/seal/skills/seal-fda-510k-predicate-research.md
- name: seal-supplier-fda-due-diligence
  slug: seal-supplier-fda-due-diligence
  url: https://artifacts.apis.io/seal/skills/seal-supplier-fda-due-diligence.md
slug: seal
tags:
- Company
- GxP
- Life Sciences
- Quality Management
- Regulatory Compliance
- FDA
- Pharmaceuticals
- Medical Devices
- MCP
- Artificial Intelligence
website: https://seal.run
---
