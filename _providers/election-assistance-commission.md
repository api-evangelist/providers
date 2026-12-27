---
access_model:
  confidence: high
  label: Free, no registration, anonymous access
  onboarding: unknown
  pricing: free
  public: true
  source:
  - plans
  - https://www.eac.gov/jsonapi
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The EAC''s federal open-data inventory, served at https://www.eac.gov/data.json and declaring conformance to the Project Open Data / DCAT-US v1.1 schema in the document itself. Probed 2026-09-06: HTTP '
  name: EAC Open Data Catalog
  slug: data-catalog
- baseURL: https://www.eac.gov/jsonapi
  baseurl_source: declared
  description: Theme block placements.
  name: Election Assistance Commission Block API
  slug: election-assistance-commission-block-api
- baseURL: https://www.eac.gov/jsonapi
  baseurl_source: declared
  conformant_ops: 8
  description: Reusable content blocks.
  name: Election Assistance Commission Block Content API
  slug: election-assistance-commission-block-content-api
- baseURL: https://www.eac.gov/jsonapi
  baseurl_source: declared
  conformant_ops: 2
  description: Contact form definitions.
  name: Election Assistance Commission Contact Form API
  slug: election-assistance-commission-contact-form-api
- baseURL: https://www.eac.gov/jsonapi
  baseurl_source: declared
  conformant_ops: 2
  description: Site date format configuration.
  name: Election Assistance Commission Date Format API
  slug: election-assistance-commission-date-format-api
- baseURL: https://www.eac.gov/jsonapi
  baseurl_source: declared
  conformant_ops: 2
  description: File entities backing media items.
  name: Election Assistance Commission File API
  slug: election-assistance-commission-file-api
- baseURL: https://www.eac.gov/jsonapi
  baseurl_source: declared
  conformant_ops: 6
  description: Media entities — documents (PDF reports, certifications, test reports), images and remote video.
  name: Election Assistance Commission Media API
  slug: election-assistance-commission-media-api
- baseURL: https://www.eac.gov/jsonapi
  baseurl_source: declared
  conformant_ops: 2
  description: Media bundle definitions.
  name: Election Assistance Commission Media Type API
  slug: election-assistance-commission-media-type-api
- baseURL: https://www.eac.gov/jsonapi
  baseurl_source: declared
  conformant_ops: 2
  description: Site menus.
  name: Election Assistance Commission Menu API
  slug: election-assistance-commission-menu-api
- baseURL: https://www.eac.gov/jsonapi
  baseurl_source: declared
  conformant_ops: 37
  description: Content nodes — the EAC's substantive records (voting systems, manufacturers, test labs, NVRA, grants, news, FAQs).
  name: Election Assistance Commission Node API
  slug: election-assistance-commission-node-api
- baseURL: https://www.eac.gov/jsonapi
  baseurl_source: declared
  conformant_ops: 2
  description: Node bundle definitions.
  name: Election Assistance Commission Node Type API
  slug: election-assistance-commission-node-type-api
- baseURL: https://www.eac.gov/jsonapi
  baseurl_source: declared
  conformant_ops: 34
  description: Layout paragraph components composing EAC landing pages.
  name: Election Assistance Commission Paragraph API
  slug: election-assistance-commission-paragraph-api
- baseURL: https://www.eac.gov/jsonapi
  baseurl_source: declared
  conformant_ops: 2
  description: Paragraph bundle definitions.
  name: Election Assistance Commission Paragraphs Type API
  slug: election-assistance-commission-paragraphs-type-api
- baseURL: https://www.eac.gov/jsonapi
  baseurl_source: declared
  description: Search page configuration.
  name: Election Assistance Commission Search Page API
  slug: election-assistance-commission-search-page-api
- baseURL: https://www.eac.gov/jsonapi
  baseurl_source: declared
  conformant_ops: 70
  description: Controlled vocabularies the EAC maintains — states, certification statuses, manufacturer types, test lab statuses, document and news categories.
  name: Election Assistance Commission Taxonomy Term API
  slug: election-assistance-commission-taxonomy-term-api
artifact_total: 32
common:
- group: commercial
  href: https://artifacts.apis.io/election-assistance-commission/plans/election-assistance-commission-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/election-assistance-commission-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/election-assistance-commission/rate-limits/election-assistance-commission-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/election-assistance-commission-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/election-assistance-commission/finops/election-assistance-commission-finops.yml
  title: ''
  type: FinOps
  url: finops/election-assistance-commission-finops.yml
- group: other
  href: https://artifacts.apis.io/election-assistance-commission/overlays/election-assistance-commission-jsonapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/election-assistance-commission-jsonapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/election-assistance-commission/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: EAC Website
  type: Website
  url: https://www.eac.gov
- group: other
  title: EAC Research and Data
  type: ResearchAndData
  url: https://www.eac.gov/research-and-data
- group: docs
  title: EAC Research and Data
  type: Documentation
  url: https://www.eac.gov/research-and-data
- group: other
  title: Election Administration and Voting Survey
  type: Datasets
  url: https://www.eac.gov/research-and-data/studies-and-reports
- group: other
  title: Voluntary Voting System Guidelines
  type: Standards
  url: https://www.eac.gov/voting-equipment/voluntary-voting-system-guidelines
- group: other
  title: EAC News RSS Feed
  type: RSS
  url: https://www.eac.gov/rss.xml
- group: company
  title: EAC News
  type: Newsroom
  url: https://www.eac.gov/news
- group: company
  title: EAC Blogs
  type: Blog
  url: https://www.eac.gov/blogs
- group: operate
  title: Contact the EAC
  type: Contact
  url: https://www.eac.gov/contact
- group: operate
  title: Contact the EAC
  type: Support
  url: https://www.eac.gov/contact
- group: build
  title: EAC on GitHub
  type: GitHubOrganization
  url: https://github.com/eacgov
- group: commercial
  title: EAC Privacy Statement
  type: PrivacyPolicy
  url: https://www.eac.gov/main/privacy-statement
- group: other
  title: EAC Accessibility Statement
  type: Accessibility
  url: https://www.eac.gov/accessibility-statement
- group: other
  title: Freedom of Information Act (FOIA)
  type: FOIA
  url: https://www.eac.gov/foia/freedom-information-act-foia
- group: auth
  title: EAC Vulnerability Disclosure Policy
  type: Security
  url: https://www.eac.gov/vulnerability-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/election-assistance-commission/security/election-assistance-commission-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/election-assistance-commission-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/election-assistance-commission/security/election-assistance-commission-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/election-assistance-commission-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/election-assistance-commission/well-known/election-assistance-commission-well-known.yml
  title: ''
  type: X-WellKnownProbe
  url: well-known/election-assistance-commission-well-known.yml
- group: build
  href: https://artifacts.apis.io/election-assistance-commission/packages/election-assistance-commission-packages.yml
  title: ''
  type: Packages
  url: packages/election-assistance-commission-packages.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/u-s-election-assistance-commission
- group: other
  href: https://artifacts.apis.io/election-assistance-commission/privacy/election-assistance-commission-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/election-assistance-commission-privacy-policy.yml
created: '2024-12-03'
description: 'The U.S. Election Assistance Commission (EAC) is an independent, bipartisan federal commission established by the Help America Vote Act of 2002 (HAVA). It adopts the Voluntary Voting System Guidelines, accredits voting system test laboratories, certifies voting systems, administers and audits HAVA grant funds, and is the national clearinghouse for election administration information. The EAC publishes no developer portal, no API documentation and no API key programme, but serves two real anonymous machine surfaces it does not advertise: a live read-only JSON:API 1.0 at https://www.eac.gov/jsonapi (Drupal 10, 216 resource types) carrying the certified voting system register, accredited test labs, manufacturers, Engineering Change Orders, Notices of Clarification, NVRA state pages, per-state registration deadlines, HAVA grant financials and 561 Clearinghouse Awards; and a Project Open Data v1.1 catalog at https://www.eac.gov/data.json listing the EAVS bulk datasets. Both verified.'
examples:
- key_count: 3
  name: Election Assistance Commission Eco Collection Example
  slug: election-assistance-commission-eco-collection-example
- key_count: 2
  name: Election Assistance Commission Error 400 Example
  slug: election-assistance-commission-error-400-example
- key_count: 2
  name: Election Assistance Commission Error 405 Readonly Example
  slug: election-assistance-commission-error-405-readonly-example
- key_count: 3
  name: Election Assistance Commission Jsonapi Index Example
  slug: election-assistance-commission-jsonapi-index-example
- key_count: 3
  name: Election Assistance Commission State Voter Info Example
  slug: election-assistance-commission-state-voter-info-example
- key_count: 4
  name: Election Assistance Commission Test Lab Sparse Fieldset Example
  slug: election-assistance-commission-test-lab-sparse-fieldset-example
- key_count: 4
  name: Election Assistance Commission Voting System Collection Example
  slug: election-assistance-commission-voting-system-collection-example
finops:
- has_sources: false
  method: generated
  name: Election Assistance Commission Finops
  primary_unit: request
  service_category: API
  slug: election-assistance-commission-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/election-assistance-commission.png
layout: provider
modified: '2026-09-06'
name: Election Assistance Commission
nav: Providers
network: true
overview: 'Election Assistance Commission publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Block API, Block Content API, Contact Form API, and 12 more. Tagged areas include Federal Government, Elections, Voting, Open Data, and Voting Systems.


  The Election Assistance Commission catalog on APIs.io includes 1 Spectral governance ruleset.


  Election Assistance Commission''s developer surface includes documentation, engineering blog, support, and 23 more developer resources.'
plans:
- name: Election Assistance Commission Plans Pricing
  plan_count: 0
  slug: election-assistance-commission-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Election Assistance Commission Rate Limits
  slug: election-assistance-commission-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Election Assistance Commission API Rules
  rule_count: 51
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 3
  slug: election-assistance-commission-rules
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.41
      facet: regulatory
      mean: 13.3
      score: 29.4
      weight: 0.15
    base: 35.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.95
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 5.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 47.0
    contract_quality: 54.6
    developer_ergonomics: 29.7
    discoverability: 58.9
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 38.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 29.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/election-assistance-commission/election-assistance-commission-2026-06-20T180552.png
security:
- kind: authentication
  name: Election Assistance Commission Authentication
  slug: election-assistance-commission-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Election Assistance Commission Domain Security
  slug: election-assistance-commission-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Election Assistance Commission Vulnerability Disclosure
  slug: election-assistance-commission-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: eac-hava-grant-and-clearinghouse-research
  slug: election-assistance-commission-hava-grant-and-clearinghouse-research
  url: https://artifacts.apis.io/election-assistance-commission/skills/election-assistance-commission-hava-grant-and-clearinghouse-research.md
- name: eac-state-voter-information
  slug: election-assistance-commission-state-voter-information
  url: https://artifacts.apis.io/election-assistance-commission/skills/election-assistance-commission-state-voter-information.md
- name: eac-voting-system-certification-lookup
  slug: election-assistance-commission-voting-system-certification-lookup
  url: https://artifacts.apis.io/election-assistance-commission/skills/election-assistance-commission-voting-system-certification-lookup.md
slug: election-assistance-commission
tags:
- Federal Government
- Elections
- Voting
- Open Data
- Voting Systems
- Certification
- Government Data
- JSON:API
- Public Records
website: https://www.eac.gov
---
