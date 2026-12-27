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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: UK Civil Aviation Authority Agentic Access
  operation_count: 2
  slug: uk-caa-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://consultations.caa.co.uk/api/2.4
  baseurl_source: declared
  conformant_ops: 1
  description: The Citizen Space (Delib) public consultation API deployed on the CAA's consultations domain. Two documented methods — json_search_results and json_consultation_details — return published CAA consulta
  name: CAA Consultations API
  slug: caa-consultations-api
arazzos:
- description: Search the UK Civil Aviation Authority's published consultation activities, then pull the full detail record for the first match.
  name: Track UK CAA consultations
  slug: uk-caa-track-consultations
artifact_total: 15
collections:
- collection_type: open
  name: CAA Consultations API (Citizen Space 2.4)
  slug: open-uk-caa-consultations-api
common:
- group: design
  href: https://artifacts.apis.io/uk-caa/rules/uk-caa-rules.yml
  title: ''
  type: Spectral
  url: rules/uk-caa-rules.yml
- group: design
  href: https://artifacts.apis.io/uk-caa/json-ld/uk-caa-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/uk-caa-context.jsonld
- group: operate
  href: https://artifacts.apis.io/uk-caa/lifecycle/uk-caa-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/uk-caa-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/uk-caa/hosts/uk-caa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uk-caa-hosts.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.caa.co.uk/drones/open-category/getting-started-with-drones-and-model-aircraft/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.caa.co.uk/commercial-industry/aerodromes/safeguarding/terms-of-reference/
- group: start
  title: ''
  type: SignUp
  url: https://register-drones.caa.co.uk/my-registration
- group: company
  title: ''
  type: Newsroom
  url: https://www.caa.co.uk/newsroom/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.caa.co.uk
- group: other
  href: https://artifacts.apis.io/uk-caa/capabilities/uk-caa-capability-edges.yml
  title: UK Civil Aviation Authority Business Capability Map
  type: CapabilityMap
  url: capabilities/uk-caa-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/uk-caa/mcp/uk-caa-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/uk-caa-mcp.yml
- group: agent
  href: https://artifacts.apis.io/uk-caa/agentic-access/uk-caa-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/uk-caa-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/uk-caa/security/uk-caa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/uk-caa-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/uk-caa/security/uk-caa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uk-caa-domain-security.yml
- group: auth
  title: CAA Vulnerability Disclosure Policy
  type: Security
  url: https://www.caa.co.uk/website-policies/vulnerability-disclosure-policy/
- group: agent
  href: https://artifacts.apis.io/uk-caa/well-known/uk-caa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uk-caa-well-known.yml
- group: auth
  href: https://artifacts.apis.io/uk-caa/well-known/uk-caa-security.txt
  title: security.txt captured verbatim 2026-07-28
  type: SecurityTxt
  url: well-known/uk-caa-security.txt
- group: agent
  href: https://artifacts.apis.io/uk-caa/llms/uk-caa-llms.txt
  title: CAA llms.txt (provider-published, captured verbatim)
  type: LLMsTxt
  url: llms/uk-caa-llms.txt
- group: agent
  href: https://artifacts.apis.io/uk-caa/llms/uk-caa-atol-llms.txt
  title: ATOL llms.txt (provider-published, captured verbatim)
  type: LLMsTxt
  url: llms/uk-caa-atol-llms.txt
- group: design
  href: https://artifacts.apis.io/uk-caa/conventions/uk-caa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/uk-caa-conventions.yml
- group: design
  href: https://artifacts.apis.io/uk-caa/lifecycle/uk-caa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/uk-caa-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/uk-caa/changelog/uk-caa-changelog.yml
  title: Citizen Space API version history reconstructed from the 2.0-2.4 reference pages
  type: ChangeLog
  url: changelog/uk-caa-changelog.yml
- group: design
  href: https://artifacts.apis.io/uk-caa/conformance/uk-caa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uk-caa-conformance.yml
- group: design
  href: https://artifacts.apis.io/uk-caa/errors/uk-caa-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/uk-caa-problem-types.yml
- group: design
  href: https://artifacts.apis.io/uk-caa/data-model/uk-caa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/uk-caa-data-model.yml
- group: design
  href: https://artifacts.apis.io/uk-caa/vocabulary/uk-caa-vocabulary.yml
  title: UK CAA consultation vocabulary — 19 workspaces, 47 audiences, 43 interests, derived from 294 live activities
  type: Vocabulary
  url: vocabulary/uk-caa-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/uk-caa/packages/uk-caa-packages.yml
  title: Registry search record — the CAA publishes no SDK or client library in any language
  type: Packages
  url: packages/uk-caa-packages.yml
- group: agent
  href: https://artifacts.apis.io/uk-caa/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/uk-caa/arazzo/uk-caa-track-consultations.yml
  title: Track UK CAA consultations
  type: Arazzo
  url: arazzo/uk-caa-track-consultations.yml
- group: company
  title: ''
  type: Website
  url: https://www.caa.co.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://www.caa.co.uk/data-and-analysis/
- group: docs
  title: CAA publications (CAP documents) — the authoritative regulatory library
  type: Documentation
  url: https://www.caa.co.uk/publications/
- group: commercial
  title: G-INFO forms and fees — pricing and licence terms for the UK aircraft register data product. The CAA's only published price list for machine-usable data; there is no API pricing because there is no commercial API programme.
  type: Pricing
  url: https://www.caa.co.uk/aircraft-register/g-info/g-info-forms-and-fees/
- group: company
  title: ''
  type: Blog
  url: https://www.caa.co.uk/newsroom/news/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/civil-aviation-authority
- group: other
  title: ''
  type: X
  url: https://x.com/UK_CAA
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/UKCAA
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/uk.caa
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://www.caa.co.uk/website-policies/vulnerability-disclosure-policy/
- group: auth
  title: ''
  type: SecurityTxt
  url: https://www.caa.co.uk/.well-known/security.txt
- group: start
  title: CAA Customer Portal — ADFS sign-in for licence and certificate holders. NOT a developer portal; the CAA publishes none.
  type: CustomerPortal
  url: https://portal.caa.co.uk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.caa.co.uk/about-us/the-civil-aviation-authority/general-privacy-notice/
- group: operate
  title: Contact the CAA (general enquiries — there is no developer support channel)
  type: Support
  url: https://www.caa.co.uk/about-us/information-requests/contact-us/
- group: other
  title: ''
  type: Accessibility
  url: https://www.caa.co.uk/website-policies/accessibility-statement/
- group: start
  title: ''
  type: Registry
  url: https://www.caa.co.uk/aircraft-register/g-info/search-g-info/
- group: start
  title: ''
  type: Registry
  url: https://www.caa.co.uk/atol-protection/check-an-atol/search-atol-holders/
- group: other
  title: ''
  type: Dataset
  url: https://www.caa.co.uk/data-and-analysis/uk-aviation-market/airports/uk-airport-data/
- group: other
  title: ''
  type: Dataset
  url: https://www.caa.co.uk/data-and-analysis/uk-aviation-market/flight-punctuality/uk-flight-punctuality-statistics/
- group: other
  title: ''
  type: Dataset
  url: https://www.caa.co.uk/atol-protection/check-an-atol/atol-reports/
- group: other
  title: ''
  type: Dataset
  url: https://ckan.publishing.service.gov.uk/api/3/action/organization_show?id=civil-aviation-authority
- group: commercial
  title: ''
  type: Legal
  url: https://www.caa.co.uk/atol-protection/atol-requirements-for-the-travel-industry/do-i-need-an-atol/
- group: commercial
  title: ''
  type: Legal
  url: https://www.caa.co.uk/atol-protection/atol-compliance/requirements-legal-obligations/airline-ticket-agents/
- group: commercial
  title: ''
  type: Legal
  url: https://www.caa.co.uk/about-us/information-requests/accessing-information-held-by-the-caa/
- group: other
  href: https://artifacts.apis.io/uk-caa/privacy/uk-caa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/uk-caa-privacy-policy.yml
created: '2026-07-28'
description: 'The UK Civil Aviation Authority (CAA) is the United Kingdom''s independent aviation regulator and a public corporation of the Department for Transport. It licenses UK airlines, registers UK civil aircraft on the G-INFO register, regulates airspace and airports, economically regulates Heathrow and Gatwick, enforces UK air passenger rights, and — the part that matters most to travel distribution — runs the Air Travel Organiser''s Licence (ATOL) scheme, which is the statutory gate every business selling flight-inclusive packages to UK consumers must pass through, including sellers established outside the UK. The CAA sits above the distribution chain rather than inside it: it does not distribute inventory, does not operate a GDS or NDC connection, and has no NDC posture of its own. Its API posture is thin and honest to record — there is no developer portal, no OpenAPI, and no published aviation data API. The only documented, self-serve, key-free public API on a CAA domain is the
  Citizen Space (Delib) consultation API at consultations.caa.co.uk/api, a vendor platform API rather than an aviation data API. The aviation surfaces that do exist — the G-INFO aircraft register search and the Check an ATOL search — are undocumented ASP.NET JSON backends whose CORS policy is locked to www.caa.co.uk and which are reCAPTCHA-gated. Bulk aviation data is delivered as CSV, PDF and XLSX files behind opaque GUID download URLs, and the full G-INFO aircraft register is a paid subscription emailed as an MS Excel file licensed for use on a single PC. Home market is the United Kingdom.'
examples:
- key_count: 31
  name: UK Civil Aviation Authority Json Consultation Details All
  slug: uk-caa-json-consultation-details-all
image: https://www.caa.co.uk/apple-touch-icon.png
json_schemas:
- name: Consultation activity
  property_count: 32
  slug: uk-caa-activity
- name: RelatedLink
  property_count: 2
  slug: uk-caa-related-link
- name: SupportingDocument
  property_count: 3
  slug: uk-caa-supporting-document
- name: Term
  property_count: 2
  slug: uk-caa-term
jsonld:
- class_count: 4
  name: Uk Caa Context
  property_count: 34
  slug: uk-caa-context
layout: provider
modified: '2026-07-28'
name: UK Civil Aviation Authority
nav: Providers
network: true
overview: 'UK Civil Aviation Authority is listed with 1 API on the [APIs.io](https://apis.io/) network: CAA Consultations API. Tagged areas include Travel, United Kingdom, Aviation, Airlines, and Airports.


  The UK Civil Aviation Authority catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  UK Civil Aviation Authority''s developer surface includes getting-started guide, signup flow, changelog, documentation, pricing, engineering blog, YouTube channel, and 47 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: UK Civil Aviation Authority API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: uk-caa-rules
score:
  band: developing
  composite: 52.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 13.3
      score: 27.3
      weight: 0.15
    base: 50.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.83
  coverage:
    artifact_dirs: 38
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 72.9
    developer_ergonomics: 45.9
    discoverability: 85.7
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 52.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 27.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/uk-caa/uk-caa-2026-09-02T164750.png
security:
- kind: authentication
  name: UK Civil Aviation Authority Authentication
  slug: uk-caa-authentication
  summary_line: none · 0 schemes
- kind: domain-security
  name: UK Civil Aviation Authority Domain Security
  slug: uk-caa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: UK Civil Aviation Authority Vulnerability Disclosure
  slug: uk-caa-vulnerability-disclosure
  summary_line: security.txt
skill_count: 1
skills:
- name: track-uk-caa-consultations
  slug: uk-caa-track-caa-consultations
  url: https://artifacts.apis.io/uk-caa/skills/uk-caa-track-caa-consultations.md
slug: uk-caa
tags:
- Travel
- United Kingdom
- Aviation
- Airlines
- Airports
- Regulator
- Government
- Consumer Protection
- Open Data
website: https://www.caa.co.uk/
---
