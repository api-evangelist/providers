---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.7
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 53
  human_in_the_loop: 0
  name: Bitvore Agentic Access
  operation_count: 121
  slug: bitvore-agentic-access
  summary_line: 121 operations · 53 acting
api_count: 6
apis:
- baseURL: https://api.bitvore.com/muni/alerts/
  baseurl_source: declared
  description: Alerts API
  name: Bitvore Alert API
  slug: bitvore-alert-api-api
- baseURL: https://api.bitvore.com/bondapi/
  baseurl_source: declared
  description: Municipal Bond API
  name: Bitvore Bond API
  slug: bitvore-bond-api
- baseURL: https://api.bitvore.com/corpnews/
  baseurl_source: declared
  description: Corp News API
  name: Bitvore Corporate News API
  slug: bitvore-corporate-news-api
- baseURL: https://api.bitvore.com/v2/corp/
  baseurl_source: declared
  description: Export Files and Reports
  name: Bitvore Datasets API
  slug: bitvore-datasets-api-api
- baseURL: https://api.bitvore.com/econnews/
  baseurl_source: declared
  description: Economic News API
  name: Bitvore Economic News API
  slug: bitvore-economic-news-api
- baseURL: https://api.bitvore.com/entityapi/
  baseurl_source: declared
  description: Entity API
  name: Bitvore Entity API
  slug: bitvore-entity-api
- baseURL: https://api.bitvore.com/v2/corp/
  baseurl_source: declared
  description: Financial Filings, Submissions and Summaries
  name: Bitvore Filings API
  slug: bitvore-filings-api-api
- baseURL: https://api.bitvore.com/financialfiling/
  baseurl_source: declared
  description: Financial Filings API
  name: Bitvore Financial Filings API
  slug: bitvore-financial-filings-api
- baseURL: https://api.bitvore.com/idapi/
  baseurl_source: declared
  description: Identification API
  name: Bitvore Identification API
  slug: bitvore-identification-api
- baseURL: https://api.bitvore.com/intelapi/
  baseurl_source: declared
  description: Intelligence API
  name: Bitvore Intel API
  slug: bitvore-intel-api
- baseURL: https://api.bitvore.com/muni/api/
  baseurl_source: declared
  description: Municipal API
  name: Bitvore Muni API
  slug: bitvore-muni-api-api
- baseURL: https://api.bitvore.com/muninews/
  baseurl_source: declared
  description: Muni News API
  name: Bitvore Muni News API
  slug: bitvore-muni-news-api
- baseURL: https://api.bitvore.com/v2/
  baseurl_source: declared
  description: Precision and Economic News
  name: Bitvore News API
  slug: bitvore-news-api-api
- baseURL: https://api.bitvore.com/v2/corp/
  baseurl_source: declared
  description: Organization Details and Search
  name: Bitvore Organizations API
  slug: bitvore-organizations-api-api
- baseURL: https://api.bitvore.com/portfolioapi/
  baseurl_source: declared
  description: Portfolio API
  name: Bitvore Portfolio API
  slug: bitvore-portfolio-api
- baseURL: https://api.bitvore.com/v2/
  baseurl_source: declared
  description: Manage Organization-based Portfolios
  name: Bitvore Portfolios API
  slug: bitvore-portfolios-api-api
- baseURL: https://api.bitvore.com/v2/corp/
  baseurl_source: declared
  description: Organization Scores
  name: Bitvore Sentiment Scores API
  slug: bitvore-sentiment-scores-api-api
- baseURL: https://api.bitvore.com/sentimentscores/
  baseurl_source: declared
  description: Company Sentiment Score API
  name: Bitvore Sentiment Scores API
  slug: bitvore-sentiment-scores-api
- baseURL: https://api.bitvore.com/muni/alerts/
  baseurl_source: declared
  description: Bitvore OAuth2 Authorization Server API
  name: Bitvore O Auth2 API
  slug: bitvore-oauth2-api
artifact_total: 50
collections:
- collection_type: open
  name: Deprecated Custom Alert API API
  slug: open-bitvore-alert-api-api
- collection_type: open
  name: Deprecated Custom Bond API
  slug: open-bitvore-bond-api
- collection_type: open
  name: Bitvore Legacy Corporate News API
  slug: open-bitvore-corporate-news-api
- collection_type: open
  name: Corporate Datasets API API
  slug: open-bitvore-datasets-api-api
- collection_type: open
  name: Bitvore Legacy Economic News API
  slug: open-bitvore-economic-news-api
- collection_type: open
  name: Bitvore Legacy Entity API
  slug: open-bitvore-entity-api
- collection_type: open
  name: Corporate Filings API API
  slug: open-bitvore-filings-api-api
- collection_type: open
  name: Bitvore Legacy Financial Filings API
  slug: open-bitvore-financial-filings-api
- collection_type: open
  name: Bitvore Legacy Identification API
  slug: open-bitvore-identification-api
- collection_type: open
  name: Deprecated Custom Intel API
  slug: open-bitvore-intel-api
- collection_type: open
  name: Deprecated Custom Muni API API
  slug: open-bitvore-muni-api-api
- collection_type: open
  name: Bitvore Legacy Muni News API
  slug: open-bitvore-muni-news-api
- collection_type: open
  name: Bitvore News API API
  slug: open-bitvore-news-api-api
- collection_type: open
  name: Security O Auth2 API
  slug: open-bitvore-oauth2-api
- collection_type: open
  name: Corporate Organizations API API
  slug: open-bitvore-organizations-api-api
- collection_type: open
  name: Bitvore Legacy Portfolio API
  slug: open-bitvore-portfolio-api
- collection_type: open
  name: Bitvore Portfolios API API
  slug: open-bitvore-portfolios-api-api
- collection_type: open
  name: Corporate Sentiment Scores API API
  slug: open-bitvore-sentiment-scores-api-api
- collection_type: open
  name: Bitvore Legacy Sentiment Scores API
  slug: open-bitvore-sentiment-scores-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://bondwave.com/feed/
- group: other
  href: https://artifacts.apis.io/bitvore/capabilities/bitvore-capability-edges.yml
  title: Bitvore Business Capability Map
  type: CapabilityMap
  url: capabilities/bitvore-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bitvore/agentic-access/bitvore-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bitvore-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/bitvore/overlays/bitvore-corporate-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bitvore-corporate-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://bondwave.com/muni-news/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.bitvore.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.bitvore.com/v2/docs/api-reference
- group: docs
  title: ''
  type: APIReference
  url: https://developer.bitvore.com/v2/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.bitvore.com/v2/getting-started
- group: start
  title: ''
  type: SignUp
  url: https://developer.bitvore.com/get-access
- group: operate
  title: ''
  type: Support
  url: mailto:support@bitvore.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bitvore
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.bitvore.com/v2/release
- group: operate
  href: https://artifacts.apis.io/bitvore/changelog/bitvore-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bitvore-changelog.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.bitvore.com/v2/release
- group: design
  href: https://artifacts.apis.io/bitvore/lifecycle/bitvore-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bitvore-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/bitvore/authentication/bitvore-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bitvore-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bitvore/scopes/bitvore-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bitvore-scopes.yml
- group: design
  href: https://artifacts.apis.io/bitvore/conventions/bitvore-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bitvore-conventions.yml
- group: design
  href: https://artifacts.apis.io/bitvore/errors/bitvore-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bitvore-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bitvore/conformance/bitvore-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bitvore-conformance.yml
- group: design
  href: https://artifacts.apis.io/bitvore/data-model/bitvore-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bitvore-data-model.yml
- group: design
  href: https://artifacts.apis.io/bitvore/data-model/bitvore-dataset-export-schema.yml
  title: ''
  type: DataModel
  url: data-model/bitvore-dataset-export-schema.yml
- group: operate
  href: https://artifacts.apis.io/bitvore/rate-limits/bitvore-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bitvore-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bitvore/plans/bitvore-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bitvore-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/bitvore/sandbox/bitvore-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bitvore-sandbox.yml
- group: build
  href: https://artifacts.apis.io/bitvore/packages/bitvore-packages.yml
  title: ''
  type: Packages
  url: packages/bitvore-packages.yml
- group: auth
  href: https://artifacts.apis.io/bitvore/security/bitvore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitvore-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bitvore/llms/bitvore-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bitvore-llms.txt
- group: agent
  href: https://artifacts.apis.io/bitvore/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/bitvore/mcp/bitvore-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/bitvore-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/bitvore/vocabulary/bitvore-signals.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bitvore-signals.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://developer.bitvore.com/v2/docs/api-reference/signals
- group: company
  title: ''
  type: Blog
  url: https://bondwave.com/posts-archive/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bondwave.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bondwave.com/legal-information/
created: '2026-08-07'
description: 'Bitvore Corp. builds Cellenus, an AI/NLP platform that reads unstructured public text — global news, press releases, SEC filings and proxy statements, earnings-call transcripts — and turns it into structured material business events, signals, trended sentiment, and growth and risk scores. Coverage spans 500,000+ surveilled companies across 60,000+ sources, sold as two separately licensed datasets: Cellenus Corporate Intelligence (corporate and economic news, organizations, financial filings, sentiment scores) and Cellenus Municipal (municipal bond news by CUSIP, location, FIPS and sector), with an ESG signal and scoring layer over both. Access is by REST API, bulk dataset and changeset exports, and a Microsoft-certified Power Platform connector. Bitvore''s fixed-income data-analytics unit was acquired by BondWave in November 2024; bitvore.com now redirects to bondwave.com/muni-news/, while developer.bitvore.com and api.bitvore.com remain live and serving the Cellenus API surface.'
image: https://conn-afd-prod-endpoint-bmc9bqahasf3grgk.b01.azurefd.net/u/shgogna/version-mismatches-special-train/1.0.1670.3520/bitvorecellenus/icon.png
layout: provider
modified: '2026-10-06'
name: Bitvore
nav: Providers
network: true
overview: 'Bitvore publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Alert API, Bond API, Corporate News API, and 16 more. Tagged areas include Financial Data, Market Intelligence, Alternative Data, News API, and Natural Language Processing.


  The Bitvore catalog on APIs.io includes 1 Spectral governance ruleset.


  Bitvore''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, changelog, authentication, and 29 more developer resources.'
plans:
- name: Bitvore Plans Pricing
  plan_count: 0
  slug: bitvore-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 1
  name: Bitvore Rate Limits
  slug: bitvore-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Bitvore API Rules
  rule_count: 66
  severity_counts:
    error: 48
    hint: 0
    info: 6
    warn: 12
  slug: bitvore-rules
scopes:
- name: Bitvore Scopes
  scope_count: 1
  slug: bitvore-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 13.3
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.64
  coverage:
    artifact_dirs: 30
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 55.9
    developer_ergonomics: 27.3
    discoverability: 78.6
    operational_transparency: 23.8
  previous_composite: 37.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 29.1
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bitvore/bitvore-2026-08-07T162558.png
security:
- kind: authentication
  name: Bitvore Authentication
  slug: bitvore-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Bitvore Domain Security
  slug: bitvore-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: Authenticate against the Bitvore Cellenus API
  slug: bitvore-authenticate
- name: Surveil a company for material business events
  slug: bitvore-corporate-news-surveillance
- name: Export Cellenus datasets and reconcile with changesets
  slug: bitvore-dataset-and-changeset-export
- name: Find municipal bond news by CUSIP, location or sector
  slug: bitvore-muni-bond-news
- name: Load a portfolio into Bitvore and monitor it
  slug: bitvore-portfolio-monitoring
slug: bitvore
tags:
- Financial Data
- Market Intelligence
- Alternative Data
- News API
- Natural Language Processing
- ESG
- Municipal Bonds
- Credit Risk
- Company Data
- Sentiment Analysis
- Unstructured Data
- Fixed Income
website: https://bondwave.com/muni-news/
---
