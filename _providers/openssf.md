---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: OpenSSF Agentic Access
  operation_count: 6
  slug: openssf-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 2
apis:
- description: Sigstore is an OpenSSF-hosted standard and service for signing, verifying, and protecting software. The public-good Sigstore instance exposes Fulcio (code-signing certificate authority) and Rekor (tra
  name: Sigstore Public Good APIs
  slug: sigstore-api
- description: GUAC aggregates software supply-chain security metadata (SBOMs, attestations, vulnerabilities, signatures) into a queryable graph. GUAC exposes a GraphQL API for supply-chain queries when self-hosted.
  name: GUAC (Graph for Understanding Artifact Composition)
  slug: guac-api
- baseURL: https://api.osv.dev
  baseurl_source: declared
  description: The Projects API from OpenSSF — 1 operation(s) for projects.
  name: OpenSSF Projects API
  slug: openssf-projects-api
- baseURL: https://api.osv.dev
  baseurl_source: declared
  description: The Query API from OpenSSF — 1 operation(s) for query.
  name: OpenSSF Query API
  slug: openssf-query-api
- baseURL: https://api.osv.dev
  baseurl_source: declared
  description: The Querybatch API from OpenSSF — 1 operation(s) for querybatch.
  name: OpenSSF Querybatch API
  slug: openssf-querybatch-api
- baseURL: https://api.osv.dev
  baseurl_source: declared
  description: The V1experimental API from OpenSSF — 2 operation(s) for v1experimental.
  name: OpenSSF V1experimental API
  slug: openssf-v1experimental-api
- baseURL: https://api.osv.dev
  baseurl_source: declared
  description: The Vulns API from OpenSSF — 1 operation(s) for vulns.
  name: OpenSSF Vulns API
  slug: openssf-vulns-api
artifact_total: 23
collections:
- collection_type: open
  name: OSV (Open Source Vulnerabilities) API
  slug: open-openssf-osv
- collection_type: open
  name: OSV (Open Source Vulnerabilities) Projects API
  slug: open-openssf-projects-api
- collection_type: open
  name: OSV (Open Source Vulnerabilities) Projects Query API
  slug: open-openssf-query-api
- collection_type: open
  name: OSV (Open Source Vulnerabilities) Projects Querybatch API
  slug: open-openssf-querybatch-api
- collection_type: open
  name: OpenSSF Scorecard API
  slug: open-openssf-scorecard
- collection_type: open
  name: OSV (Open Source Vulnerabilities) Projects V1experimental API
  slug: open-openssf-v1experimental-api
- collection_type: open
  name: OSV (Open Source Vulnerabilities) Projects Vulns API
  slug: open-openssf-vulns-api
common:
- group: commercial
  href: https://artifacts.apis.io/openssf/plans/openssf-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openssf-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/openssf/rate-limits/openssf-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openssf-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openssf/finops/openssf-finops.yml
  title: ''
  type: FinOps
  url: finops/openssf-finops.yml
- group: other
  href: https://artifacts.apis.io/openssf/capabilities/openssf-capability-edges.yml
  title: OpenSSF Business Capability Map
  type: CapabilityMap
  url: capabilities/openssf-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/guacsec/guac/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/guacsec/guac/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/guacsec/guac/blob/main/SECURITY-INSIGHTS.yml
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/guacsec/guac/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/guacsec/guac/blob/main/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/openssf/agentic-access/openssf-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openssf-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/openssf/security/openssf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openssf-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/openssf
- group: company
  title: OpenSSF
  type: Website
  url: https://openssf.org/
- group: docs
  title: OpenSSF Documentation
  type: Documentation
  url: https://openssf.org/resources/
- group: start
  title: Projects Directory
  type: Portal
  url: https://openssf.org/projects/
- group: company
  title: OpenSSF Blog
  type: Blog
  url: https://openssf.org/blog/
- group: build
  title: OpenSSF GitHub
  type: GitHubOrganization
  url: https://github.com/ossf
- group: build
  title: OSV Schema
  type: GitHubRepository
  url: https://github.com/ossf/osv-schema
- group: build
  title: Scorecard
  type: GitHubRepository
  url: https://github.com/ossf/scorecard
- group: build
  title: Sigstore GitHub
  type: GitHubOrganization
  url: https://github.com/sigstore
- group: commercial
  title: Apache 2.0
  type: License
  url: https://www.apache.org/licenses/LICENSE-2.0
- group: operate
  title: OpenSSF Community
  type: Community
  url: https://openssf.org/community/
- group: operate
  title: OpenSSF Slack
  type: Slack
  url: https://slack.openssf.org/
created: '2026-03-16'
description: The Open Source Security Foundation (OpenSSF) is a collaborative initiative under the Linux Foundation dedicated to improving the security of open source software. It brings together industry leaders, developers, and security experts to address vulnerabilities, enhance supply chain security, and develop security tools and best practices. OpenSSF stewards a number of projects with public REST APIs, including the OSV (Open Source Vulnerabilities) database, the Scorecard automated security health-check service, and Sigstore signing infrastructure.
finops:
- has_sources: false
  method: generated
  name: OpenSSF Finops
  primary_unit: request
  service_category: API
  slug: openssf-finops
  template: true
graphqls:
- description: GUAC aggregates software supply-chain security metadata (SBOMs, attestations, vulnerabilities, signatures) into a queryable graph. GUAC exposes a GraphQL API for supply-chain queries when self-hosted.
  name: OpenSSF GraphQL API
  slug: openssf-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openssf.png
json_schemas:
- name: OSV Vulnerability
  property_count: 14
  slug: openssf-osv-vulnerability
jsonld:
- class_count: 7
  name: Openssf Context
  property_count: 0
  slug: openssf-context
layout: provider
modified: '2026-05-19'
name: OpenSSF
nav: Providers
network: true
overview: 'OpenSSF publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Projects API, Query API, Querybatch API, and 4 more. Tagged areas include Linux Foundation, Open Source, Security, Supply Chain, and Vulnerabilities.


  The OpenSSF catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenSSF''s developer surface includes documentation, developer portal, engineering blog, and 20 more developer resources.'
plans:
- name: OpenSSF Plans Pricing
  plan_count: 3
  slug: openssf-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: OpenSSF Rate Limits
  slug: openssf-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: OpenSSF — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: openssf-jsonschema-spectral-rules
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.98
  coverage:
    artifact_dirs: 18
    catalog_earned: 59.7
    catalog_earned_first_party: 0.0
    catalog_gap: 55.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 62.2
    developer_ergonomics: 25.6
    discoverability: 73.2
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/openssf/openssf-2026-06-20T191036.png
security:
- kind: domain-security
  name: OpenSSF Domain Security
  slug: openssf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: openssf
tags:
- Linux Foundation
- Open Source
- Security
- Supply Chain
- Vulnerabilities
website: https://openssf.org/
---
