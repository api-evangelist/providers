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
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Praxikon Agentic Access
  operation_count: 22
  slug: praxikon-com-agentic-access
  summary_line: 22 operations · 3 acting
api_count: 1
apis:
- baseURL: https://www.praxikon.com
  baseurl_source: declared
  description: Stateless, deterministic implementation-map assessment using fixed answer codes. No profile is persisted.
  name: Praxikon Assessment API
  slug: praxikon-com-assessment-api
- baseURL: https://www.praxikon.com
  baseurl_source: declared
  description: Material regulatory changes and their implementation impact.
  name: Praxikon Changes API
  slug: praxikon-com-changes-api
- baseURL: https://www.praxikon.com
  baseurl_source: declared
  description: Dated public log of substantive corrections to the knowledge layer.
  name: Praxikon Corrections API
  slug: praxikon-com-corrections-api
- baseURL: https://www.praxikon.com
  baseurl_source: declared
  description: The release description of the published dataset, and the machine-readable description of this API.
  name: Praxikon Dataset API
  slug: praxikon-com-dataset-api
- baseURL: https://www.praxikon.com
  baseurl_source: declared
  description: What changed in the knowledge layer between two reference points, per object, with material changes separated from editorial ones.
  name: Praxikon Diff API
  slug: praxikon-com-diff-api
- baseURL: https://www.praxikon.com
  baseurl_source: declared
  description: Designated authorities, implementing-law status and dated enforcement events per member state. Every entry carries a primary source.
  name: Praxikon Enforcement API
  slug: praxikon-com-enforcement-api
- baseURL: https://www.praxikon.com
  baseurl_source: declared
  description: Typed objects in the implementation graph.
  name: Praxikon Entities API
  slug: praxikon-com-entities-api
- baseURL: https://www.praxikon.com
  baseurl_source: declared
  description: Whether what moved in the knowledge layer touches one assessed dossier. Stateless, with no subscription and no register of who holds which manifest.
  name: Praxikon Impact API
  slug: praxikon-com-impact-api
- baseURL: https://www.praxikon.com
  baseurl_source: declared
  description: 'The Regulatory Manifest: a portable, versioned dossier object for one assessed system, computed on request and never stored. No account, no server-side copy, no retrievable history. Archiving the mani'
  name: Praxikon Manifest API
  slug: praxikon-com-manifest-api
- baseURL: https://www.praxikon.com
  baseurl_source: declared
  description: Actor-linked obligations with actions, evidence and source-grounded statements.
  name: Praxikon Obligations API
  slug: praxikon-com-obligations-api
- baseURL: https://www.praxikon.com
  baseurl_source: declared
  description: Deterministic text retrieval over the published graph.
  name: Praxikon Search API
  slug: praxikon-com-search-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/praxikon-com/capabilities/praxikon-com-capability-edges.yml
  title: Praxikon Business Capability Map
  type: CapabilityMap
  url: capabilities/praxikon-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/praxikon-com/agentic-access/praxikon-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/praxikon-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/praxikon-com/rules/praxikon-com-rules.yml
  title: ''
  type: Spectral
  url: rules/praxikon-com-rules.yml
- group: design
  href: https://artifacts.apis.io/praxikon-com/json-ld/praxikon-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/praxikon-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/praxikon-com/vocabulary/praxikon-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/praxikon-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/praxikon-com/data-model/praxikon-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/praxikon-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/praxikon-com/changelog/praxikon-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/praxikon-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/praxikon-com/errors/praxikon-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/praxikon-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/praxikon-com/conformance/praxikon-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/praxikon-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/praxikon-com/llms/praxikon-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/praxikon-com-llms.txt
- group: other
  href: https://artifacts.apis.io/praxikon-com/hosts/praxikon-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/praxikon-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.praxikon.com/nl/legal/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.praxikon.com/nl/case-studies/registerplicht-algorithm-registry
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.praxikon.com/nl/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.praxikon.com/nl/press
- group: docs
  title: ''
  type: APIReference
  url: https://www.praxikon.com/nl/developers
- group: auth
  href: https://artifacts.apis.io/praxikon-com/security/praxikon-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/praxikon-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://praxikon.com/
created: '2026-11-21'
description: Praxikon provides AI and privacy compliance consulting services, helping organizations align with the EU GDPR, AI Act, and related regulations. Their offerings include AI-agent safety scans, privacy impact assessments, and legal advisory for AI deployments. Based in the Netherlands, Praxikon serves clients across Europe, delivering expertise in data protection, risk management, and regulatory compliance for AI systems.
image: https://www.praxikon.com/nl/opengraph-image
json_schemas:
- name: DatasetDescription
  property_count: 13
  slug: praxikon-com-dataset-description
- name: DiffEnvelope
  property_count: 3
  slug: praxikon-com-diff-envelope
- name: EnforcementEnvelope
  property_count: 4
  slug: praxikon-com-enforcement-envelope
- name: ImplementationSnapshot
  property_count: 16
  slug: praxikon-com-implementation-snapshot
- name: NalevingIndexEnvelope
  property_count: 3
  slug: praxikon-com-naleving-index-envelope
- name: StatusEnvelope
  property_count: 3
  slug: praxikon-com-status-envelope
jsonld:
- class_count: 88
  name: Praxikon Com Context
  property_count: 378
  slug: praxikon-com-context
layout: provider
modified: '2026-11-21'
name: Praxikon
nav: Providers
network: true
overview: 'Praxikon publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Assessment API, Changes API, Corrections API, and 8 more. Tagged areas include Company, Artificial Intelligence, Privacy, Compliance, and Consulting.


  The Praxikon catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Praxikon''s developer surface includes changelog, signup flow, API reference, and 15 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Praxikon API Rules
  rule_count: 62
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 10
  slug: praxikon-com-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.46
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 69.4
    developer_ergonomics: 7.0
    discoverability: 75.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Praxikon Domain Security
  slug: praxikon-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: praxikon-com
tags:
- Company
- Artificial Intelligence
- Privacy
- Compliance
- Consulting
- Netherlands
website: https://praxikon.com/
---
