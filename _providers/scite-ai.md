---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Scite Agentic Access
  operation_count: 82
  slug: scite-ai-agentic-access
  summary_line: 82 operations · 9 acting
api_count: 1
apis:
- description: Scite API provides access to citation data, tallies, paper metadata, and reference check.
  name: Scite API
  slug: scite-api
- baseURL: https://api.scite.ai
  baseurl_source: declared
  description: 'Interact with the scite Assistant, an AI-powered research assistant that retrieves relevant scientific literature and generates cited responses. ## How It Works The assistant API is asynchronous and o'
  name: Scite Assistant API
  slug: scite-ai-assistant-api
- baseURL: https://api.scite.ai
  baseurl_source: declared
  description: Retrieve author metadata and papers by author slug.
  name: Scite Authors API
  slug: scite-ai-authors-api
- baseURL: https://api.scite.ai
  baseurl_source: declared
  description: Create, retrieve and remove collections (called Dashboards in the UI).
  name: Scite Collections API
  slug: scite-ai-collections-api
- baseURL: https://api.scite.ai
  baseurl_source: declared
  description: Search patents, clinical trials, and grants via the Resolute evidence datasets. Requires an API token with a per-dataset scope (`evidence:patents:api`, `evidence:grants:api`, `evidence:clinical-trials
  name: Scite Evidence API
  slug: scite-ai-evidence-api
- baseURL: https://api.scite.ai
  baseurl_source: declared
  description: 'DOI-level article data for a given funder (funding institution), including publisher, journal (ISSN), year and Smart Citation tallies. Build funding-spend rollups (by publisher / journal / year) from '
  name: Scite Funders API
  slug: scite-ai-funders-api
- baseURL: https://api.scite.ai
  baseurl_source: declared
  description: 'Retrieve aggregate information about journals by ISSN. ### ISSN Format ### A valid ISSN is in the format `dddd-dddC`, where: ``` - d = any decimal digit (0-9) - C = checksum (0-9 or X) ```'
  name: Scite Journal API
  slug: scite-ai-journal-api
- baseURL: https://api.scite.ai
  baseurl_source: declared
  description: Get recommended papers to read given a DOI. Using the Recommendations API for commercial or research use requires a separate license agreement not covered by individual plans. Please email sales@scite
  name: Scite Paper recommendations API
  slug: scite-ai-paper-recommendations-api
- baseURL: https://api.scite.ai
  baseurl_source: declared
  description: Retrieve paper metadata by DOI. Paper metadata includes such fields as title, journal, detectededitorial notices and so on.
  name: Scite Papers API
  slug: scite-ai-papers-api
- baseURL: https://api.scite.ai
  baseurl_source: declared
  description: 'Schedule and retrieve reference check jobs. Note that a paid license is required for this feature (please email sales@scite.ai for more information). For an example output report: [see here](https://s'
  name: Scite Reference Check API
  slug: scite-ai-reference-check-api
- baseURL: https://api.scite.ai
  baseurl_source: declared
  description: Retrieve references to and from publications by DOI. Note that these endpoints require an API token for usage.
  name: Scite References API
  slug: scite-ai-references-api
- baseURL: https://api.scite.ai
  baseurl_source: declared
  description: Search metadata and citation statements in scite. Using the Search API for commercial or research use requires a separate license agreement not covered by individual plans. Please email sales@scite.ai
  name: Scite Search API
  slug: scite-ai-search-api
- baseURL: https://api.scite.ai
  baseurl_source: declared
  description: Retrieve citations at the in-text level between and from papers by DOI. For example, given a DOI, get a list of citing DOIs including the section and classification of each citation statement. Snippet
  name: Scite Smart Citation Graph API
  slug: scite-ai-smart-citation-graph-api
- baseURL: https://api.scite.ai
  baseurl_source: declared
  description: Retrieve scite smart citation tallies by DOI.
  name: Scite Tallies API
  slug: scite-ai-tallies-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/scite-ai/capabilities/scite-ai-capability-edges.yml
  title: Scite Business Capability Map
  type: CapabilityMap
  url: capabilities/scite-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/scite-ai/agentic-access/scite-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scite-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/scite-ai/plans/scite-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scite-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/scite-ai/rules/scite-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/scite-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/scite-ai/json-ld/scite-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scite-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/scite-ai/vocabulary/scite-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scite-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/scite-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/scite-ai/data-model/scite-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scite-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/scite-ai/changelog/scite-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/scite-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/scite-ai/authentication/scite-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scite-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/scite-ai/errors/scite-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scite-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scite-ai/conformance/scite-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scite-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scite-ai/llms/scite-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scite-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/scite-ai/a2a/scite-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/scite-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/scite-ai/well-known/scite-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scite-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/scite-ai/hosts/scite-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scite-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/scite-ai/vendors/scite-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scite-ai-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.scite.ai
- group: start
  title: ''
  type: Login
  url: https://scite.ai/log-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.scite.ai/changelog
- group: auth
  href: https://artifacts.apis.io/scite-ai/security/scite-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scite-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scite.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.scite.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.scite.ai/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.scite.ai/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.scite.ai/pricing-and-plans
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scite.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scite.ai/policy
- group: company
  title: ''
  type: Blog
  url: https://scite.ai/blog
created: '2026-11-23'
description: Scite provides AI‑powered tools for researchers to discover, evaluate, and organize scientific literature. Part of the Research Solutions family, Scite indexes over 1.6 billion citations, partners with 44+ publishers, and serves 2 million users worldwide. Its platform offers Smart Citations that show supporting or contradicting evidence for claims, an AI assistant, full‑text search, collections, and integration with tools like Zotero.
image: https://cdn.scite.ai/assets/images/scite-og.jpg
jsonld:
- class_count: 120
  name: Scite Ai Context
  property_count: 477
  slug: scite-ai-context
layout: provider
modified: '2026-11-23'
name: Scite
nav: Providers
network: true
overview: 'Scite publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Assistant API, Authors API, Collections API, and 11 more. Tagged areas include Artificial Intelligence, Research, Literature, Citations, and Analytics.


  The Scite catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Scite''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 22 more developer resources.'
plans:
- name: Scite Plans Pricing
  plan_count: 3
  slug: scite-ai-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Scite API Rules
  rule_count: 51
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 8
  slug: scite-ai-rules
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.6
  coverage:
    artifact_dirs: 24
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 60.9
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Scite Authentication
  slug: scite-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Scite Domain Security
  slug: scite-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: scite-ai-create-collection-with-note-and-file
  slug: scite-ai-create-collection-with-note-and-file
  url: https://artifacts.apis.io/scite-ai/skills/scite-ai-create-collection-with-note-and-file.md
- name: scite-ai-evidence-patent-search
  slug: scite-ai-evidence-patent-search
  url: https://artifacts.apis.io/scite-ai/skills/scite-ai-evidence-patent-search.md
- name: scite-ai-get-paper-by-pmid
  slug: scite-ai-get-paper-by-pmid
  url: https://artifacts.apis.io/scite-ai/skills/scite-ai-get-paper-by-pmid.md
- name: scite-ai-get-tallies-and-specific-tally
  slug: scite-ai-get-tallies-and-specific-tally
  url: https://artifacts.apis.io/scite-ai/skills/scite-ai-get-tallies-and-specific-tally.md
- name: scite-ai-journal-metrics
  slug: scite-ai-journal-metrics
  url: https://artifacts.apis.io/scite-ai/skills/scite-ai-journal-metrics.md
slug: scite-ai
tags:
- Artificial Intelligence
- Research
- Literature
- Citations
- Analytics
- Platform
website: https://scite.ai/
---
