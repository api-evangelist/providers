---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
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
    auth_clarity: negotiable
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
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Taylor's University Agentic Access
  operation_count: 11
  slug: taylors-agentic-access
  summary_line: 11 operations
api_count: 1
apis:
- baseURL: https://librarycatalogue.taylors.edu.my/api/v1
  baseurl_source: declared
  description: REST API of the Taylor's University Library catalog, served under /api/v1 by a Koha integrated library system that Taylor's self-hosts (librarycatalogue.taylors.edu.my resolves through librarycatalogu
  name: Taylor's Library Koha REST API
  slug: library-rest
- description: OAI-PMH 2.0 data provider exposed by the Koha-powered Taylor's Library catalog for harvesting bibliographic metadata. The Identify response returns repositoryName "Taylor's Library", protocolVersion 2
  name: Taylor's Library OAI-PMH
  slug: library-oai
- description: The Taylor's e-Repository runs DSpace CRIS 2022.01.01 self-hosted at irepo.taylors.edu.my (resolving through irepo.wip.taylors.edu.my to 103.145.155.17 — again Taylor's own infrastructure, no vendor C
  name: Taylor's e-Repository DSpace CRIS REST API
  slug: irepo-rest
- description: OAI-PMH 2.0 data provider for the DSpace CRIS e-Repository, Identifying as repositoryName "Taylor's University Library", repositoryIdentifier irepo.taylors.edu.my, protocolVersion 2.0, earliestDatesta
  name: Taylor's e-Repository OAI-PMH
  slug: irepo-oai
- description: Taylor's operates a Microsoft Entra ID tenant, 0a39ee13-5c27-420c-b0af-8e65c6929055, branded "Taylor's Education Group", as the identity provider behind taylors.edu.my. The realm is NameSpaceType "Man
  name: Taylor's University Identity Federation (Microsoft Entra ID)
  slug: entra-identity-federation
- description: Taylor's University Press is Crossref member 37785, registered at Subang Jaya, Selangor, Malaysia, holding DOI prefix 10.58946 with 70 deposited DOIs. This is a membership fact about the institution —
  name: Taylor's University Crossref Membership
  slug: crossref-membership
- description: Taylor's University is registered in the Research Organization Registry as ror.org/0498pcx51, located Subang Jaya, Malaysia, cross-walked to Crossref Funder ID 501100011915, GRID grid.452879.5, ISNI 0
  name: Taylor's University ROR Registration
  slug: ror-registration
artifact_total: 32
collections:
- collection_type: open
  name: Taylor's Library Koha REST checkouts API
  slug: open-taylors-checkouts-api
- collection_type: open
  name: Taylor's Library Koha REST checkouts holds API
  slug: open-taylors-holds-api
- collection_type: open
  name: Taylor's Library Koha REST checkouts item_types API
  slug: open-taylors-item-types-api
- collection_type: open
  name: Taylor's Library Koha REST checkouts items API
  slug: open-taylors-items-api
- collection_type: open
  name: Taylor's Library Koha REST checkouts libraries API
  slug: open-taylors-libraries-api
- collection_type: open
  name: Taylor's Library Koha REST checkouts patrons API
  slug: open-taylors-patrons-api
common:
- group: agent
  href: https://artifacts.apis.io/taylors/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/taylors/rules/taylors-rules.yml
  title: ''
  type: Spectral
  url: rules/taylors-rules.yml
- group: design
  href: https://artifacts.apis.io/taylors/rules/taylors-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/taylors-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/taylors/data-model/taylors-data-model.yml
  title: ''
  type: DataModel
  url: data-model/taylors-data-model.yml
- group: design
  href: https://artifacts.apis.io/taylors/errors/taylors-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/taylors-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/taylors/llms/taylors-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taylors-llms.txt
- group: other
  href: https://artifacts.apis.io/taylors/hosts/taylors-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taylors-hosts.yml
- group: other
  href: https://artifacts.apis.io/taylors/vendors/taylors-vendors.yml
  title: ''
  type: Vendors
  url: vendors/taylors-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.taylors.edu.my/terms-conditions/
- group: other
  title: ''
  type: Leadership
  url: https://www.taylors.edu.my/leadership/
- group: company
  title: ''
  type: Website
  url: https://www.taylors.edu.my
- group: docs
  title: ''
  type: APIReference
  url: https://librarycatalogue.taylors.edu.my/api/v1/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://librarycatalogue.taylors.edu.my/
- group: other
  title: ''
  type: ResearchRepository
  url: https://irepo.taylors.edu.my/
- group: other
  title: ''
  type: IdentityFederation
  url: https://login.microsoftonline.com/taylors.edu.my/v2.0/.well-known/openid-configuration
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://university.taylors.edu.my/en/privacy-policy.html
- group: operate
  title: ''
  type: Support
  url: https://university.taylors.edu.my/en/get-in-touch/contact-information.html
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Taylors-University
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/taylor's-university/
- group: design
  href: https://artifacts.apis.io/taylors/conformance/taylors-conformance.yml
  title: ''
  type: Conformance
  url: conformance/taylors-conformance.yml
- group: other
  href: https://artifacts.apis.io/taylors/capabilities/taylors-capability-edges.yml
  title: Taylor's University Business Capability Map
  type: CapabilityMap
  url: capabilities/taylors-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/taylors/agentic-access/taylors-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/taylors-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/taylors/security/taylors-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taylors-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/taylors/authentication/taylors-authentication.yml
  title: ''
  type: Authentication
  url: authentication/taylors-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/taylors/plans/taylors-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/taylors-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/taylors/rate-limits/taylors-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/taylors-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/taylors/finops/taylors-finops.yml
  title: ''
  type: FinOps
  url: finops/taylors-finops.yml
- group: other
  href: https://artifacts.apis.io/taylors/review.yml
  title: ''
  type: Review
  url: review.yml
- group: other
  href: https://artifacts.apis.io/taylors/privacy/taylors-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/taylors-privacy-policy.yml
created: '2026-06-03'
description: 'Taylor''s University is a private research university in Subang Jaya, Selangor, Malaysia, ranked #251 in the QS World University Rankings 2025. It operates no developer portal, no public API programme and no public code: the Taylors-University GitHub organisation has existed since 2020 and still holds zero public repositories. What it does operate, on its own infrastructure under taylors.edu.my, are four live machine-readable surfaces — a self-hosted Koha library system exposing a REST API at /api/v1 and an OAI-PMH 2.0 data provider, and a self-hosted DSpace CRIS e-Repository exposing a HAL+JSON REST API at /server/api and a second OAI-PMH 2.0 provider. Both REST contracts are the upstream products'' own documents (Koha Development Team; DSpace CRIS 2022.01.01) running on Taylor''s servers: the deployment, the data and the DOIs are the institution''s, the contract is not. Identity runs through a Microsoft Entra ID tenant whose SAML 2.0 and OpenID Connect metadata are publicly
  retrievable, and the institution is registered with ROR and holds a Crossref membership through Taylor''s University Press. No open data portal, no course-catalog or timetable API, and no institution-operated developer documentation were found.'
examples:
- key_count: 16
  name: Taylor's University Getcheckout Example
  slug: taylors-getCheckout-example
- key_count: 24
  name: Taylor's University Getitem Example
  slug: taylors-getItem-example
- key_count: 23
  name: Taylor's University Getpatron Example
  slug: taylors-getPatron-example
finops:
- has_sources: true
  method: generated
  name: Taylor's University Finops
  primary_unit: ''
  service_category: Education
  slug: taylors-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/taylors.png
json_schemas:
- name: Koha Checkout
  property_count: 16
  slug: taylors-checkout
- name: Koha Hold
  property_count: 20
  slug: taylors-hold
- name: Koha Item
  property_count: 24
  slug: taylors-item
- name: Koha Patron
  property_count: 23
  slug: taylors-patron
json_structures:
- name: Taylor's University Item Structure
  property_count: 20
  slug: taylors-item-structure
- name: Taylor's University Patron Structure
  property_count: 18
  slug: taylors-patron-structure
jsonld:
- class_count: 6
  name: Taylors Context
  property_count: 6
  slug: taylors-context
layout: provider
modified: '2026-09-01'
name: Taylor's University
nav: Providers
network: true
overview: 'Taylor''s University publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Taylor''s Library Koha REST API, and 6 more. Tagged areas include Education, Higher Education, University, Private University, and Malaysia.


  The Taylor''s University catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Taylor''s University''s developer surface includes API reference, support, GitHub presence, authentication, and 25 more developer resources.'
plans:
- name: Taylor's University Plans Pricing
  plan_count: 2
  slug: taylors-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: Taylor's University Rate Limits
  slug: taylors-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Taylor's University — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: taylors-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 7
  extends: []
  name: Taylor's University API Rules
  rule_count: 7
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 4
  slug: taylors-rules
scopes:
- name: Taylor's University Scopes
  scope_count: 0
  slug: taylors-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 46.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 18.4
      score: 28.2
      weight: 0.15
    base: 45.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.63
  coverage:
    artifact_dirs: 37
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 41.7
    contract_quality: 65.7
    developer_ergonomics: 38.8
    discoverability: 75.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - malaysia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 46.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 28.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/taylors/taylors-2026-06-20T194940.png
security:
- kind: authentication
  name: Taylor's University Authentication
  slug: taylors-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Taylor's University Domain Security
  slug: taylors-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: taylors
tags:
- Education
- Higher Education
- University
- Private University
- Malaysia
- Asia
- Library
- Library Catalog
- Institutional Repository
- Research Data
- OAI-PMH
- Identity Federation
- Koha
- DSpace
website: https://www.taylors.edu.my
---
