---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: AmeriCorps Agentic Access
  operation_count: 4
  slug: americorps-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- description: The AmeriCorps Open Data portal provides programmatic access to AmeriCorps research, evaluation, and program datasets via the Socrata Open Data API (SODA). The portal includes datasets on program outc
  name: AmeriCorps Open Data SODA API
  slug: americorps-open-data-soda-api
- baseURL: https://data.americorps.gov/resource
  baseurl_source: declared
  conformant_ops: 1
  description: Discover datasets published on the AmeriCorps open data portal.
  name: AmeriCorps Catalog API
  slug: americorps-catalog-api
- baseURL: https://data.americorps.gov/resource
  baseurl_source: declared
  conformant_ops: 0
  description: Retrieve dataset rows via the Socrata SODA resource endpoint.
  name: AmeriCorps Datasets API
  slug: americorps-datasets-api
- baseURL: https://data.americorps.gov/resource
  baseurl_source: declared
  conformant_ops: 1
  description: Retrieve dataset metadata and schema information.
  name: AmeriCorps Metadata API
  slug: americorps-metadata-api
artifact_total: 31
collections:
- collection_type: open
  name: AmeriCorps Open Data Catalog API
  slug: open-americorps-catalog-api
- collection_type: open
  name: AmeriCorps Open Data Catalog Datasets API
  slug: open-americorps-datasets-api
- collection_type: open
  name: AmeriCorps Open Data Catalog Metadata API
  slug: open-americorps-metadata-api
- collection_type: open
  name: AmeriCorps Open Data API
  slug: open-americorps
common:
- group: commercial
  href: https://artifacts.apis.io/americorps/finops/americorps-finops.yml
  title: ''
  type: FinOps
  url: finops/americorps-finops.yml
- group: agent
  href: https://artifacts.apis.io/americorps/agentic-access/americorps-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/americorps-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/americorps/security/americorps-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/americorps-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/americorps/authentication/americorps-authentication.yml
  title: ''
  type: Authentication
  url: authentication/americorps-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/americorps
- group: company
  title: ''
  type: Website
  url: https://americorps.gov
- group: start
  title: AmeriCorps Open Data Portal
  type: Portal
  url: https://data.americorps.gov
- group: other
  title: SODA Dataset Discovery Endpoint
  type: DataAPI
  url: https://data.americorps.gov/api/views
- group: start
  title: Socrata SODA API Documentation
  type: GettingStarted
  url: https://dev.socrata.com/docs/endpoints.html
- group: build
  title: AmeriCorps GitHub
  type: GitHubOrganization
  url: https://github.com/americorps
- group: other
  title: AmeriCorps DCAT-US 1.1 Open Data Catalog
  type: DataCatalog
  url: https://data.americorps.gov/data.json
- group: commercial
  title: AmeriCorps Privacy Policy
  type: PrivacyPolicy
  url: https://www.americorps.gov/about/agency-overview/privacy-policy
- group: build
  href: https://artifacts.apis.io/americorps/packages/americorps-packages.yml
  title: ''
  type: Packages
  url: packages/americorps-packages.yml
- group: agent
  href: https://artifacts.apis.io/americorps/well-known/americorps-well-known.yml
  title: /.well-known/ probe record (all paths 404 — an absence, not a surface)
  type: WellKnownProbe
  url: well-known/americorps-well-known.yml
- group: agent
  href: https://artifacts.apis.io/americorps/mcp/americorps-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/americorps-mcp.yml
- group: agent
  href: https://artifacts.apis.io/americorps/llms/americorps-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/americorps-llms.txt
- group: design
  href: https://artifacts.apis.io/americorps/conformance/americorps-conformance.yml
  title: ''
  type: Conformance
  url: conformance/americorps-conformance.yml
- group: design
  href: https://artifacts.apis.io/americorps/errors/americorps-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/americorps-problem-types.yml
- group: design
  href: https://artifacts.apis.io/americorps/lifecycle/americorps-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/americorps-lifecycle.yml
- group: operate
  title: Tyler Data & Insights (Socrata) platform status — covers the High Compliance US region this portal runs in
  type: StatusPage
  url: https://status.socrata.com
- group: design
  href: https://artifacts.apis.io/americorps/conventions/americorps-conventions.yml
  title: ''
  type: Conventions
  url: conventions/americorps-conventions.yml
- group: design
  href: https://artifacts.apis.io/americorps/data-model/americorps-data-model.yml
  title: ''
  type: DataModel
  url: data-model/americorps-data-model.yml
- group: auth
  href: https://artifacts.apis.io/americorps/security/americorps-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/americorps-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/americorps/security/americorps-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/americorps-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/americorps/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/americorps/plans/americorps-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/americorps-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/americorps/rate-limits/americorps-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/americorps-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/americorps/privacy/americorps-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/americorps-privacy-policy.yml
created: '2024-11-21'
description: AmeriCorps is a federal agency that engages millions of Americans in service to their communities through programs including AmeriCorps State and National, AmeriCorps VISTA, AmeriCorps NCCC, AmeriCorps Seniors, and the Volunteer Generation Fund. Established in 1993 under the Corporation for National and Community Service (CNCS), AmeriCorps addresses critical community needs in education, disaster response, environmental conservation, economic opportunity, and healthy futures. The agency operates the AmeriCorps Open Data portal (data.americorps.gov) providing programmatic access to research, evaluation, and program data via the Socrata Open Data API (SODA).
features:
- description: Program engaging more than 75,000 Americans in intensive service through nonprofits, schools, public agencies, and community organizations addressing critical needs across all 50 states.
  name: AmeriCorps State and National
- description: Volunteers in Service to America (VISTA) program placing members with nonprofits and public agencies to build capacity and fight poverty.
  name: AmeriCorps VISTA
- description: National Civilian Community Corps residential service program for young adults completing team-based service projects on environmental and disaster relief efforts.
  name: AmeriCorps NCCC
- description: Programs engaging adults 55 and older in volunteer service through RSVP, Foster Grandparents, and Senior Companions programs.
  name: AmeriCorps Seniors
- description: Research and evaluation data portal (data.americorps.gov) providing SODA API access to program effectiveness studies, member outcome data, and ROI analyses.
  name: Evidence Exchange Open Data
- description: Grant program supporting organizations that recruit, manage, and support volunteers to meet critical community needs.
  name: Volunteer Generation Fund
finops:
- has_sources: true
  method: derived
  name: AmeriCorps Finops
  primary_unit: ''
  service_category: ''
  slug: americorps-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/americorps.png
integrations:
- description: Standard Socrata SODA API integration enabling applications to query, filter, and aggregate AmeriCorps program data programmatically.
  name: Socrata Open Data API
- description: OData V2 and V4 endpoints enabling connection to Microsoft Excel, Tableau, Power BI, and other business intelligence tools.
  name: OData Endpoints
- description: AmeriCorps eGrants system for grantee organizations to submit applications, manage awards, and report on AmeriCorps program activities.
  name: eGrants Grant Management System
layout: provider
modified: '2026-09-02'
name: AmeriCorps
nav: Providers
network: true
overview: 'AmeriCorps publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Catalog API, Datasets API, Metadata API, and 1 more. Tagged areas include Federal Government, National Service, Volunteerism, Community Development, and Civic Engagement.


  The AmeriCorps catalog on APIs.io includes 1 Spectral governance ruleset.


  AmeriCorps'' developer surface includes authentication, developer portal, getting-started guide, and 25 more developer resources.'
plans:
- name: AmeriCorps Plans Pricing
  plan_count: 0
  slug: americorps-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: AmeriCorps Rate Limits
  slug: americorps-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: AmeriCorps API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: americorps-rules
score:
  band: developing
  composite: 41.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.49
      facet: regulatory
      mean: 18.4
      score: 28.3
      weight: 0.15
    base: 40.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.89
  coverage:
    artifact_dirs: 32
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 31.8
    contract_quality: 57.1
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 41.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: fedramp
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/americorps/americorps-2026-06-20T171928.png
security:
- kind: authentication
  name: AmeriCorps Authentication
  slug: americorps-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: AmeriCorps Domain Security
  slug: americorps-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: AmeriCorps Vulnerability Disclosure
  slug: americorps-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: americorps-find-a-dataset
  slug: americorps-find-a-dataset
  url: https://artifacts.apis.io/americorps/skills/americorps-find-a-dataset.md
- name: americorps-query-a-dataset
  slug: americorps-query-a-dataset
  url: https://artifacts.apis.io/americorps/skills/americorps-query-a-dataset.md
slug: americorps
tags:
- Federal Government
- National Service
- Volunteerism
- Community Development
- Civic Engagement
- Education
- Disaster Response
- Environmental Conservation
use_cases:
- description: Accessing AmeriCorps program evaluation reports and impact data via the SODA API to conduct independent research on national service effectiveness.
  name: Program Evaluation Research
- description: Partners and grantees accessing program data and reporting resources to manage AmeriCorps grants and measure member outcomes.
  name: Grant Management and Reporting
- description: Analyzing volunteer engagement patterns, member satisfaction data, and civic participation trends using AmeriCorps open datasets.
  name: Volunteer Engagement Analytics
- description: Accessing return-on-investment studies, evidence snapshots, and program outcome data to support policy development and advocacy for national service.
  name: Policy and Advocacy Research
website: https://americorps.gov
---
