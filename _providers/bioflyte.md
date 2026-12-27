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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: na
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
  score: 21.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 109
  human_in_the_loop: 0
  name: BioFlyte Agentic Access
  operation_count: 147
  slug: bioflyte-agentic-access
  summary_line: 147 operations · 109 acting
api_count: 1
apis:
- baseURL: https://portal.bioflyte.com
  baseurl_source: declared
  description: The Alert API from BioFlyte — 4 operation(s) for alert.
  name: BioFlyte Alert API
  slug: bioflyte-alert-api
- baseURL: https://portal.bioflyte.com
  baseurl_source: declared
  description: The Client API from BioFlyte — 1 operation(s) for client.
  name: BioFlyte Client API
  slug: bioflyte-client-api
- baseURL: https://portal.bioflyte.com
  baseurl_source: declared
  description: The Files API from BioFlyte — 3 operation(s) for files.
  name: BioFlyte Files API
  slug: bioflyte-files-api
- baseURL: https://portal.bioflyte.com
  baseurl_source: declared
  description: The Filters API from BioFlyte — 22 operation(s) for filters.
  name: BioFlyte Filters API
  slug: bioflyte-filters-api
- baseURL: https://portal.bioflyte.com
  baseurl_source: declared
  description: The Locations API from BioFlyte — 1 operation(s) for locations.
  name: BioFlyte Locations API
  slug: bioflyte-locations-api
- baseURL: https://portal.bioflyte.com
  baseurl_source: declared
  description: The Organization API from BioFlyte — 1 operation(s) for organization.
  name: BioFlyte Organization API
  slug: bioflyte-organization-api
- baseURL: https://portal.bioflyte.com
  baseurl_source: declared
  description: The Permissions API from BioFlyte — 4 operation(s) for permissions.
  name: BioFlyte Permissions API
  slug: bioflyte-permissions-api
- baseURL: https://portal.bioflyte.com
  baseurl_source: declared
  description: The RequestHelp API from BioFlyte — 1 operation(s) for requesthelp.
  name: BioFlyte Request Help API
  slug: bioflyte-requesthelp-api
- baseURL: https://portal.bioflyte.com
  baseurl_source: declared
  description: The Test API from BioFlyte — 3 operation(s) for test.
  name: BioFlyte Test API
  slug: bioflyte-test-api
- description: 'The public WordPress REST API (wp-json) of the BioFlyte website at www.bioflyte.com: the route index of the site''s content management system, catalogued as one site surface rather than as separate API'
  name: BioFlyte Website (WordPress REST)
  slug: bioflyte-com-website-wordpress-rest
artifact_total: 39
asyncapis:
- description: ''
  name: Bioflyte Event Surface
  slug: bioflyte-event-surface
collections:
- collection_type: open
  name: AdminWeb Alert API
  slug: open-bioflyte-alert-api
- collection_type: open
  name: AdminWeb Client API
  slug: open-bioflyte-client-api
- collection_type: open
  name: BioFlyte Content API (WordPress REST wp/v2) Comments API
  slug: open-bioflyte-comments-api
- collection_type: open
  name: BioFlyte Content API (WordPress REST wp/v2)
  slug: open-bioflyte-content
- collection_type: open
  name: BioFlyte Content API (WordPress REST wp/v2) Discovery API
  slug: open-bioflyte-discovery-api
- collection_type: open
  name: AdminWeb Files API
  slug: open-bioflyte-files-api
- collection_type: open
  name: AdminWeb Filters API
  slug: open-bioflyte-filters-api
- collection_type: open
  name: AdminWeb Locations API
  slug: open-bioflyte-locations-api
- collection_type: open
  name: BioFlyte Content API (WordPress REST wp/v2) Media API
  slug: open-bioflyte-media-api
- collection_type: open
  name: AdminWeb Organization API
  slug: open-bioflyte-organization-api
- collection_type: open
  name: BioFlyte Content API (WordPress REST wp/v2) Pages API
  slug: open-bioflyte-pages-api
- collection_type: open
  name: AdminWeb Permissions API
  slug: open-bioflyte-permissions-api
- collection_type: open
  name: AdminWeb
  slug: open-bioflyte-portal-openapi-original
- collection_type: open
  name: BioFlyte Content API (WordPress REST wp/v2) Press Releases API
  slug: open-bioflyte-press-releases-api
- collection_type: open
  name: BioFlyte Content API (WordPress REST wp/v2) Projects API
  slug: open-bioflyte-projects-api
- collection_type: open
  name: AdminWeb Request Help API
  slug: open-bioflyte-requesthelp-api
- collection_type: open
  name: BioFlyte Content API (WordPress REST wp/v2) Resources API
  slug: open-bioflyte-resources-api
- collection_type: open
  name: BioFlyte Content API (WordPress REST wp/v2) Search API
  slug: open-bioflyte-search-api
- collection_type: open
  name: BioFlyte Content API (WordPress REST wp/v2) Settings API
  slug: open-bioflyte-settings-api
- collection_type: open
  name: BioFlyte Content API (WordPress REST wp/v2) Taxonomy API
  slug: open-bioflyte-taxonomy-api
- collection_type: open
  name: AdminWeb Test API
  slug: open-bioflyte-test-api
- collection_type: open
  name: BioFlyte Content API (WordPress REST wp/v2) Users API
  slug: open-bioflyte-users-api
common:
- group: other
  href: https://artifacts.apis.io/bioflyte/overlays/bioflyte-content-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bioflyte-content-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/bioflyte/security/bioflyte-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bioflyte-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bioflyte/agentic-access/bioflyte-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bioflyte-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bioflyte/authentication/bioflyte-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bioflyte-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.bioflyte.com/
- group: other
  title: ''
  type: Products
  url: https://www.bioflyte.com/products/
- group: other
  title: ''
  type: Technology
  url: https://www.bioflyte.com/technology/
- group: other
  title: ''
  type: MarketSegments
  url: https://www.bioflyte.com/market-segments/
- group: company
  title: ''
  type: Blog
  url: https://www.bioflyte.com/resources/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.bioflyte.com/feed/
- group: company
  title: ''
  type: News
  url: https://www.bioflyte.com/category/news/
- group: company
  title: ''
  type: Press
  url: https://www.bioflyte.com/category/press-release/
- group: other
  title: ''
  type: Team
  url: https://www.bioflyte.com/team/
- group: company
  title: ''
  type: Careers
  url: https://www.bioflyte.com/careers/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bioflyte.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bioflyte.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bioflyte
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/bioflyte
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCyQX9veCJkSi6pIgQ9dA1PQ
- group: build
  href: https://artifacts.apis.io/bioflyte/packages/bioflyte-packages.yml
  title: ''
  type: Packages
  url: packages/bioflyte-packages.yml
- group: agent
  href: https://artifacts.apis.io/bioflyte/llms/bioflyte-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bioflyte-llms.txt
- group: agent
  href: https://artifacts.apis.io/bioflyte/well-known/bioflyte-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bioflyte-well-known.yml
- group: design
  href: https://artifacts.apis.io/bioflyte/conventions/bioflyte-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bioflyte-conventions.yml
- group: design
  href: https://artifacts.apis.io/bioflyte/conformance/bioflyte-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bioflyte-conformance.yml
- group: design
  href: https://artifacts.apis.io/bioflyte/lifecycle/bioflyte-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bioflyte-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/bioflyte/mcp/bioflyte-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/bioflyte-mcp.yml
- group: build
  href: https://artifacts.apis.io/bioflyte/mcp/bioflyte-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/bioflyte-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/bioflyte/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/bioflyte/terms/bioflyte-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bioflyte-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bioflyte/privacy/bioflyte-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bioflyte-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bioflyte/eligibility/bioflyte-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bioflyte-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bioflyte/ai-preferences/bioflyte-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bioflyte-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bioflyte/data-license/bioflyte-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bioflyte-data-license.yml
created: '2026-08-07'
description: 'BioFlyte, Inc. is an Albuquerque, New Mexico based biodefense instrument company founded in 2020 by Charles Call that commercializes a fieldable class of aerosol time-of-flight mass spectrometers for identifying airborne biological and low-volatility chemical threats. Its BioTOF z200 bioaerosol identifier autonomously collects, detects and identifies airborne biothreats for critical-infrastructure sites such as airports, arenas, transit hubs and federal buildings, and its MailScreen z200 workstation identifies hazardous biological powders in mail and parcels. The instruments pair an aerosol sample collector with robotic sample handling, archiving and UV-laser ionization, then match the resulting mass spectra against a threat library using AI/ML algorithms; the threat library and software updates are delivered through the cloud and the sensor is operated locally from a Windows-based tablet Command Console. BioFlyte has raised a $1.25M seed round (2020), a $6.1M Series A (2022)
  and a $5.4M Series B (2023), holds a U.S. Department of Homeland Security SAFETY Act Qualified Anti-Terrorism Technology designation and a U.S. Air Force SBIR Phase II contract, and has run deployments and pilots with Pittsburgh International Airport, SoBran and Los Alamos National Laboratory. BioFlyte publishes no developer program, API documentation, SDK, portal or pricing page. It does run two machine-readable API surfaces that a member of the public can reach: the fleet and alerting API behind its customer portal at portal.bioflyte.com, an ASP.NET Core service ("AdminWeb") whose OpenAPI 3.0.1 description is served openly at /swagger/v1/swagger.json even though every one of its 40 operations redirects an unauthenticated caller to a login page; and the anonymously readable WordPress REST API (wp/v2) on www.bioflyte.com, which serves the press-release newsroom, the Resources library of blog posts and whitepapers, the marketing pages, the media library, taxonomies and site search as JSON.'
image: https://www.bioflyte.com/wp-content/uploads/2023/07/cropped-favicon-512.png
layout: provider
modified: '2026-08-07'
name: BioFlyte
nav: Providers
network: true
overview: 'BioFlyte publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Alert API, Client API, Files API, and 7 more. Tagged areas include Company, Biodefense, Biothreat Detection, Mass Spectrometry, and Aerosol Monitoring.


  The BioFlyte catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  BioFlyte''s developer surface includes authentication, engineering blog, product news, YouTube channel, and 29 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: BioFlyte API Rules
  rule_count: 53
  severity_counts:
    error: 46
    hint: 0
    info: 4
    warn: 3
  slug: bioflyte-rules
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.14
  coverage:
    artifact_dirs: 30
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 35.3
    developer_ergonomics: 22.7
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 25.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 57.1
      derived: 12
      marker_coverage: 100.0
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bioflyte/bioflyte-2026-08-07T162453.png
security:
- kind: authentication
  name: BioFlyte Authentication
  slug: bioflyte-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: BioFlyte Domain Security
  slug: bioflyte-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Harvest BioFlyte whitepapers and blog posts
  slug: bioflyte-harvest-resources
  url: https://artifacts.apis.io/bioflyte/skills/bioflyte-harvest-resources.md
- name: Track BioFlyte announcements
  slug: bioflyte-track-announcements
  url: https://artifacts.apis.io/bioflyte/skills/bioflyte-track-announcements.md
slug: bioflyte
tags:
- Company
- Biodefense
- Biothreat Detection
- Mass Spectrometry
- Aerosol Monitoring
- Homeland Security
- Critical Infrastructure
- Public Safety
- Sensors
- Hardware
- Artificial Intelligence
- Content
website: https://www.bioflyte.com/
---
