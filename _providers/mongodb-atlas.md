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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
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
    openapi_examples: false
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
  score: 22.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: MongoDB Atlas Agentic Access
  operation_count: 16
  slug: mongodb-atlas-agentic-access
  summary_line: 16 operations · 9 acting
api_count: 1
apis:
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: The Clusters API from MongoDB Atlas — 2 operation(s) for clusters.
  name: MongoDB Atlas Clusters API
  slug: mongodb-atlas-clusters-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: The Database Users API from MongoDB Atlas — 2 operation(s) for database users.
  name: MongoDB Atlas Database Users API
  slug: mongodb-atlas-database-users-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: The Organizations API from MongoDB Atlas — 2 operation(s) for organizations.
  name: MongoDB Atlas Organizations API
  slug: mongodb-atlas-organizations-api
- baseURL: https://cloud.mongodb.com/api/atlas/v2
  baseurl_source: declared
  description: The Projects API from MongoDB Atlas — 2 operation(s) for projects.
  name: MongoDB Atlas Projects API
  slug: mongodb-atlas-projects-api
artifact_total: 23
collections:
- collection_type: open
  name: MongoDB Atlas Administration Clusters API
  slug: open-mongodb-atlas-clusters-api
- collection_type: open
  name: MongoDB Atlas Administration Clusters Database Users API
  slug: open-mongodb-atlas-database-users-api
- collection_type: open
  name: MongoDB Atlas Administration Clusters Organizations API
  slug: open-mongodb-atlas-organizations-api
- collection_type: open
  name: MongoDB Atlas Administration Clusters Projects API
  slug: open-mongodb-atlas-projects-api
- collection_type: open
  name: MongoDB Atlas Administration API
  slug: open-mongodb-atlas
common:
- group: other
  href: https://artifacts.apis.io/mongodb-atlas/capabilities/mongodb-atlas-capability-edges.yml
  title: MongoDB Atlas Business Capability Map
  type: CapabilityMap
  url: capabilities/mongodb-atlas-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mongodb-atlas/agentic-access/mongodb-atlas-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mongodb-atlas-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mongodb-atlas/security/mongodb-atlas-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mongodb-atlas-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mongodb-atlas/security/mongodb-atlas-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mongodb-atlas-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mongodb-atlas/security/mongodb-atlas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mongodb-atlas-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mongodb-atlas/authentication/mongodb-atlas-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mongodb-atlas-authentication.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mongodb/agent-skills
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mongodb
- group: company
  title: ''
  type: Website
  url: https://www.mongodb.com/products/platform/atlas-database
- group: docs
  title: ''
  type: Documentation
  url: https://www.mongodb.com/docs/atlas/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mongodb.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://www.mongodb.com/cloud/atlas/register
- group: company
  title: ''
  type: Blog
  url: https://www.mongodb.com/blog/rss
- group: other
  href: https://artifacts.apis.io/mongodb-atlas/compliance/mongodb-atlas-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mongodb-atlas-compliance.yml
created: '2026-05-11'
description: MongoDB Atlas is a fully managed cloud database service for MongoDB, available on AWS, Google Cloud, and Microsoft Azure, with global clusters, automated backups, security, and integrated search, vector, and stream processing capabilities. The Atlas Administration API provides programmatic control over projects, clusters, users, network access, backups, and billing, and is paired with a Data API and Resource Policy APIs for full lifecycle management using HTTP Digest, API keys, or service account OAuth tokens.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mongodb-atlas.png
layout: provider
modified: '2026-05-11'
name: MongoDB Atlas
nav: Providers
network: true
overview: 'MongoDB Atlas publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Clusters API, Database Users API, Organizations API, and 1 more. Tagged areas include Database, Document Database, NoSQL, MongoDB, and Cloud Database.


  The MongoDB Atlas catalog on APIs.io includes 1 Spectral governance ruleset.


  MongoDB Atlas'' developer surface includes authentication, documentation, pricing, signup flow, engineering blog, and 9 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: MongoDB Atlas API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: mongodb-atlas-rules
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.49
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 13.6
    contract_quality: 55.7
    developer_ergonomics: 41.2
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 39.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mongodb-atlas/mongodb-atlas-2026-06-20T185729.png
security:
- kind: authentication
  name: MongoDB Atlas Authentication
  slug: mongodb-atlas-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: MongoDB Atlas Domain Security
  slug: mongodb-atlas-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MongoDB Atlas Vulnerability Disclosure
  slug: mongodb-atlas-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: MongoDB Atlas Trust Center
  slug: mongodb-atlas-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, FedRAMP, GDPR, CSA STAR
skill_count: 8
skills:
- name: mongodb-atlas-stream-processing
  slug: mongodb-atlas-stream-processing
- name: mongodb-connection
  slug: mongodb-connection
- name: mongodb-mcp-setup
  slug: mongodb-mcp-setup
- name: mongodb-natural-language-querying
  slug: mongodb-natural-language-querying
- name: mongodb-query-optimizer
  slug: mongodb-query-optimizer
- name: mongodb-schema-design
  slug: mongodb-schema-design
- name: mongodb-search-and-ai
  slug: mongodb-search-and-ai
- name: review-skill
  slug: review-skill
slug: mongodb-atlas
tags:
- Database
- Document Database
- NoSQL
- MongoDB
- Cloud Database
- Database-as-a-Service
- Vector Search
- Atlas
website: https://www.mongodb.com/products/platform/atlas-database
---
