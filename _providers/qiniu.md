---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for Qiniu Kodo object storage — bucket administration, object upload/download, stat/copy/move/delete, lifecycle and CORS rules, async fetch, and CDN prefetch/refresh. S3-compatible surface av
  name: Object Storage (Kodo)
  slug: object-storage-kodo
- description: Identity and access management API — IAM sub-users, AK/SK keypairs, groups, and permission policies scoping services/actions/resources.
  name: IAM
  slug: iam
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/qiniu/plans/qiniu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qiniu-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://news.qiniu.com/rss.xml
- group: company
  title: ''
  type: Website
  url: https://qiniu.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.qiniu.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.qiniu.com
- group: docs
  title: ''
  type: APIReference
  url: https://developer.qiniu.com/kodo/1731/api-overview
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.qiniu.com/kodo/1231/upload-process
- group: operate
  title: ''
  type: Support
  url: https://developer.qiniu.com/faq
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qiniu
- group: commercial
  title: ''
  type: Pricing
  url: https://www.qiniu.com/prices
- group: start
  title: ''
  type: Login
  url: https://sso.qiniu.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.qiniu.com/user-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qiniu.com/privacy-right
- group: agent
  href: https://artifacts.apis.io/qiniu/llms/qiniu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qiniu-llms.txt
- group: build
  href: https://artifacts.apis.io/qiniu/packages/qiniu-packages.yml
  title: ''
  type: Packages
  url: packages/qiniu-packages.yml
- group: build
  href: https://artifacts.apis.io/qiniu/packages/qiniu-packages.yml
  title: ''
  type: SDKs
  url: packages/qiniu-packages.yml
- group: build
  href: https://artifacts.apis.io/qiniu/cli/qiniu-cli.yml
  title: ''
  type: CLI
  url: cli/qiniu-cli.yml
- group: agent
  href: https://artifacts.apis.io/qiniu/mcp/qiniu-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/qiniu-mcp.yml
- group: auth
  href: https://artifacts.apis.io/qiniu/authentication/qiniu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qiniu-authentication.yml
- group: design
  href: https://artifacts.apis.io/qiniu/conventions/qiniu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/qiniu-conventions.yml
- group: design
  href: https://artifacts.apis.io/qiniu/errors/qiniu-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/qiniu-error-codes.yml
- group: design
  href: https://artifacts.apis.io/qiniu/conformance/qiniu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qiniu-conformance.yml
- group: design
  href: https://artifacts.apis.io/qiniu/data-model/qiniu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qiniu-data-model.yml
- group: auth
  href: https://artifacts.apis.io/qiniu/security/qiniu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qiniu-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/qiniu/skills/qiniu-upload-and-manage-object.md
  title: Upload and manage a Kodo object
  type: AgentSkill
  url: skills/qiniu-upload-and-manage-object.md
- group: agent
  href: https://artifacts.apis.io/qiniu/skills/qiniu-provision-iam-user.md
  title: Provision a Qiniu IAM sub-account
  type: AgentSkill
  url: skills/qiniu-provision-iam-user.md
- group: commercial
  href: https://artifacts.apis.io/qiniu/terms/qiniu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/qiniu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/qiniu/privacy/qiniu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qiniu-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/qiniu/eligibility/qiniu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/qiniu-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/qiniu/data-license/qiniu-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/qiniu-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/qiniu/skills
created: '2026-07-17'
description: Qiniu Cloud (七牛云) is a data-centric cloud infrastructure platform for storing, delivering, processing, and computing over large-scale unstructured data. Its core products are Object Storage (Kodo), CDN and full-site acceleration (DCDN), live and on-demand audio/video PaaS, intelligent media processing (Dora), and AI large-model inference and agent workflows. Developers integrate over REST APIs authenticated with AccessKey/SecretKey HMAC signatures, first-party SDKs in a dozen languages, the qshell CLI, and an official MCP server. This profile was seeded as a portfolio company of Qiming Venture Partners and enriched from Qiniu's public developer surface (developer.qiniu.com, github.com/qiniu).
image: https://www.qiniu.com/favicon.ico
layout: provider
mcp_servers:
- description: Official Qiniu Cloud MCP server exposing Kodo object storage, intelligent media processing (Dora), CDN, and live-streaming operations to MCP-capable AI clients through a unified interface.
  name: Qiniu Cloud MCP Server
  slug: qiniu-mcp-server
modified: '2026-10-06'
name: Qiniu Cloud
nav: Providers
network: true
overview: 'Qiniu Cloud is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud, Object Storage, CDN, and Media Processing.


  Qiniu Cloud''s developer surface includes documentation, API reference, getting-started guide, support, pricing, CLI, authentication, and 24 more developer resources.'
plans:
- name: Qiniu Cloud Plans Pricing
  plan_count: 10
  slug: qiniu-plans-pricing
random_paper: 30
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 37.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.03
  coverage:
    artifact_dirs: 22
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 71.5
    discoverability: 71.7
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 38.0
  provenance:
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qiniu/qiniu-2026-09-02T152528.png
security:
- kind: authentication
  name: Qiniu Cloud Authentication
  slug: qiniu-authentication
  summary_line: apiKey/hmac-signature · 3 schemes
- kind: domain-security
  name: Qiniu Cloud Domain Security
  slug: qiniu-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 2
skills:
- name: Provision a Qiniu IAM sub-account
  slug: qiniu-provision-iam-user
  url: https://artifacts.apis.io/qiniu/skills/qiniu-provision-iam-user.md
- name: Upload and manage a Kodo object
  slug: qiniu-upload-and-manage-object
  url: https://artifacts.apis.io/qiniu/skills/qiniu-upload-and-manage-object.md
slug: qiniu
tags:
- Company
- Cloud
- Object Storage
- CDN
- Media Processing
- Live Streaming
- SDK
- Artificial Intelligence
- China
website: https://qiniu.com
---
