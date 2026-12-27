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
  band: agent-aware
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 27.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: VA Heroes PH Agentic Access
  operation_count: 11
  slug: vaheroesph-com-agentic-access
  summary_line: 11 operations · 2 acting
api_count: 1
apis:
- baseURL: https://www.vaheroesph.com
  baseurl_source: declared
  description: Write operations for job applications submitted to VA Heroes PH.
  name: VA Heroes PH Applications API
  slug: vaheroesph-com-applications-api
- baseURL: https://www.vaheroesph.com
  baseurl_source: declared
  description: 'Read operations for community proof: Hero Stories and impact statistics.'
  name: VA Heroes PH Community API
  slug: vaheroesph-com-community-api
- baseURL: https://www.vaheroesph.com
  baseurl_source: declared
  description: Write operations for general contact messages.
  name: VA Heroes PH Contact API
  slug: vaheroesph-com-contact-api
- baseURL: https://www.vaheroesph.com
  baseurl_source: declared
  description: Read operations for the published Frequently Asked Questions.
  name: VA Heroes PH FAQs API
  slug: vaheroesph-com-faqs-api
- baseURL: https://www.vaheroesph.com
  baseurl_source: declared
  description: Read operations for the VA Heroes PH career and training paths.
  name: VA Heroes PH Hero Paths API
  slug: vaheroesph-com-hero-paths-api
- baseURL: https://www.vaheroesph.com
  baseurl_source: declared
  description: Organization metadata, service health and the API specification itself.
  name: VA Heroes PH System API
  slug: vaheroesph-com-system-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/vaheroesph-com/agentic-access/vaheroesph-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vaheroesph-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vaheroesph-com/rules/vaheroesph-com-rules.yml
  title: ''
  type: Spectral
  url: rules/vaheroesph-com-rules.yml
- group: design
  href: https://artifacts.apis.io/vaheroesph-com/json-ld/vaheroesph-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vaheroesph-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/vaheroesph-com/vocabulary/vaheroesph-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vaheroesph-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vaheroesph-com/data-model/vaheroesph-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vaheroesph-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/vaheroesph-com/errors/vaheroesph-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vaheroesph-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vaheroesph-com/conformance/vaheroesph-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vaheroesph-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/vaheroesph-com/hosts/vaheroesph-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vaheroesph-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/vaheroesph-com/vendors/vaheroesph-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vaheroesph-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vaheroesph-com/security/vaheroesph-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vaheroesph-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vaheroesph.com/
created: '2026-11-27'
description: VA Heroes PH helps Filipinos become virtual assistants by offering training, remote career paths, and a supportive community. The platform provides resources for skill development, job placement assistance, and networking opportunities within the global remote workforce, aiming to empower individuals in the Philippines to build sustainable online careers.
image: https://pub-bb2e103a32db4e198524a2e9ed8f35b4.r2.dev/lovp_3zr53ak245869ryq80b0vy0x8e/fce9e9d75bcf8f99349e6a4eb0cdc0ec_1794951587082.png
json_schemas:
- name: ApplicationRequest
  property_count: 6
  slug: vaheroesph-com-application-request
- name: ContactRequest
  property_count: 5
  slug: vaheroesph-com-contact-request
- name: Health
  property_count: 6
  slug: vaheroesph-com-health
- name: HeroPath
  property_count: 11
  slug: vaheroesph-com-hero-path
- name: SiteInfo
  property_count: 8
  slug: vaheroesph-com-site-info
- name: SubmissionReceipt
  property_count: 1
  slug: vaheroesph-com-submission-receipt
jsonld:
- class_count: 14
  name: Vaheroesph Com Context
  property_count: 42
  slug: vaheroesph-com-context
layout: provider
modified: '2026-11-27'
name: VA Heroes PH
nav: Providers
network: true
overview: 'VA Heroes PH publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Applications API, Community API, Contact API, and 3 more. Tagged areas include Company, Virtual Assistant, Training, Philippines, and Remote Work.


  The VA Heroes PH catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: VA Heroes PH API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: vaheroesph-com-rules
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.99
  coverage:
    artifact_dirs: 17
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 70.7
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - philippines
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: VA Heroes PH Domain Security
  slug: vaheroesph-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: vaheroesph-com
tags:
- Company
- Virtual Assistant
- Training
- Philippines
- Remote Work
website: https://vaheroesph.com/
---
