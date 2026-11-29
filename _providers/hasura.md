---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Hasura Agentic Access
  operation_count: 10
  slug: hasura-agentic-access
  summary_line: 10 operations · 6 acting
api_count: 1
apis:
- description: The Hasura GraphQL Engine v2 provides instant realtime GraphQL APIs on your data with fine-grained access control. Supports GraphQL queries, mutations, and subscriptions at the /v1/graphql endpoint, a
  name: Hasura GraphQL API
  slug: hasura-graphql-api
- description: The Hasura Data Delivery Network (DDN) is a metadata-driven API platform that generates instant GraphQL APIs on any data source. It provides queries, mutations, and subscriptions as root-level fields,
  name: Hasura DDN GraphQL API
  slug: hasura-ddn-graphql-api
- description: The Hasura Cloud API provides a GraphQL endpoint at https://data.pro.hasura.io/v1/graphql to programmatically create and manage Hasura Cloud projects, tenants, collaborators, and configurations. Authe
  name: Hasura Cloud API
  slug: hasura-cloud-api
- description: The PromptQL Natural Language API allows interaction with Hasura PromptQL to send natural language messages and receive AI-powered responses with streaming support. It enables accurate AI by continuou
  name: PromptQL Natural Language API
  slug: promptql-natural-language-api
- baseURL: https://my-graphql-engine.example.com
  baseurl_source: spec
  description: The Healthz API from Hasura — 1 operation(s) for healthz.
  name: Hasura Healthz API
  slug: hasura-healthz-api
- baseURL: https://my-graphql-engine.example.com
  baseurl_source: spec
  description: The Hasura Metadata API allows programmatic management of Hasura GraphQL Engine configuration. All requests are POST requests to the /v1/metadata endpoint, supporting operations for managing data sour
  name: Hasura Metadata API
  slug: hasura-metadata-api
- baseURL: https://my-graphql-engine.example.com
  baseurl_source: spec
  description: The Query API from Hasura — 1 operation(s) for query.
  name: Hasura Query API
  slug: hasura-query-api
- baseURL: https://my-graphql-engine.example.com
  baseurl_source: spec
  description: The Source Health API from Hasura — 1 operation(s) for source health.
  name: Hasura Source Health API
  slug: hasura-source-health-api
- baseURL: https://my-graphql-engine.example.com
  baseurl_source: spec
  description: The V1alpha1 API from Hasura — 2 operation(s) for v1alpha1.
  name: Hasura V1alpha1 API
  slug: hasura-v1alpha1-api
- baseURL: https://my-graphql-engine.example.com
  baseurl_source: spec
  description: The V1beta1 API from Hasura — 1 operation(s) for v1beta1.
  name: Hasura V1beta1 API
  slug: hasura-v1beta1-api
- baseURL: https://my-graphql-engine.example.com
  baseurl_source: spec
  description: The Version API from Hasura — 1 operation(s) for version.
  name: Hasura Version API
  slug: hasura-version-api
- baseURL: https://my-graphql-engine.example.com
  baseurl_source: spec
  description: The Graph QL API from Hasura — 2 operation(s) for graph ql.
  name: Hasura Graph QL API
  slug: hasura-graph-ql-api
artifact_total: 45
asyncapis:
- description: AsyncAPI definition for Hasura GraphQL Engine real-time subscriptions delivered over WebSocket at the `/v1/graphql` endpoint. Hasura supports two WebSocket subprotocols, negotiated via the `Sec-WebSoc
  name: Hasura GraphQL Subscriptions over WebSocket
  slug: hasura-asyncapi
collections:
- collection_type: postman
  name: Hasura Engine HTTP APIs Graphql API
  slug: postman-hasura-graphql-api
- collection_type: postman
  name: Hasura Engine HTTP APIs Graphql Healthz API
  slug: postman-hasura-healthz-api
- collection_type: postman
  name: Hasura Engine HTTP APIs Graphql Metadata API
  slug: postman-hasura-metadata-api
- collection_type: postman
  name: Hasura Engine HTTP APIs Graphql Query API
  slug: postman-hasura-query-api
- collection_type: postman
  name: Hasura Engine HTTP APIs Graphql Source Health API
  slug: postman-hasura-source-health-api
- collection_type: postman
  name: Hasura Engine HTTP APIs Graphql V1alpha1 API
  slug: postman-hasura-v1alpha1-api
- collection_type: postman
  name: Hasura Engine HTTP APIs Graphql V1beta1 API
  slug: postman-hasura-v1beta1-api
- collection_type: postman
  name: Hasura Engine HTTP APIs Graphql Version API
  slug: postman-hasura-version-api
- collection_type: open
  name: Hasura Engine HTTP APIs Graphql API
  slug: open-hasura-graphql-api
- collection_type: open
  name: Hasura Engine HTTP APIs Graphql Healthz API
  slug: open-hasura-healthz-api
- collection_type: open
  name: Hasura Engine HTTP APIs Graphql Metadata API
  slug: open-hasura-metadata-api
- collection_type: open
  name: Hasura Engine HTTP APIs Graphql Query API
  slug: open-hasura-query-api
- collection_type: open
  name: Hasura Engine HTTP APIs Graphql Source Health API
  slug: open-hasura-source-health-api
- collection_type: open
  name: Hasura Engine HTTP APIs Graphql V1alpha1 API
  slug: open-hasura-v1alpha1-api
- collection_type: open
  name: Hasura Engine HTTP APIs Graphql V1beta1 API
  slug: open-hasura-v1beta1-api
- collection_type: open
  name: Hasura Engine HTTP APIs Graphql Version API
  slug: open-hasura-version-api
- collection_type: open
  name: Hasura GraphQL Engine HTTP APIs
  slug: open-hasura
common:
- group: commercial
  href: https://artifacts.apis.io/hasura/plans/hasura-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hasura-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hasura/rate-limits/hasura-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hasura-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hasura/finops/hasura-finops.yml
  title: ''
  type: FinOps
  url: finops/hasura-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/hasura/overview
- group: agent
  href: https://artifacts.apis.io/hasura/agentic-access/hasura-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hasura-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hasura/security/hasura-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hasura-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hasura/security/hasura-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hasura-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hasura/security/hasura-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hasura-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hasura/authentication/hasura-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hasura-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hasura
- group: company
  title: ''
  type: Website
  url: https://hasura.io/
- group: commercial
  title: ''
  type: Plans
  url: https://hasura.io/pricing
- group: auth
  title: ''
  type: Authentication
  url: https://hasura.io/docs/2.0/auth/overview/
- group: start
  title: ''
  type: GettingStarted
  url: https://hasura.io/docs/2.0/getting-started/overview/
- group: start
  title: ''
  type: GettingStarted
  url: https://hasura.io/docs/2.0/getting-started/overview/
- group: auth
  title: ''
  type: Security
  url: https://hasura.io/docs/2.0/security/overview/
- group: build
  title: ''
  type: CLI
  url: https://hasura.io/docs/2.0/hasura-cli/overview/
- group: other
  title: ''
  type: CI/CD
  url: https://hasura.io/docs/2.0/cloud-ci-cd/index/
- group: operate
  title: ''
  type: Support
  url: https://hasura.io/docs/2.0/get-support/
- group: operate
  title: ''
  type: FAQ
  url: https://hasura.io/docs/2.0/faq/index/
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/hasura
- group: other
  title: ''
  type: Glossary
  url: https://hasura.io/docs/2.0/glossary/index/
- group: company
  title: ''
  type: Blog
  url: https://hasura.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://hasura.io/pricing
- group: other
  title: ''
  type: Customers
  url: https://hasura.io/customers
- group: learn
  title: ''
  type: Webinars
  url: https://hasura.io/events?category=Webinar#wall-section
- group: other
  title: ''
  type: Hub
  url: https://hasura.io/graphql/
- group: other
  title: ''
  type: Events
  url: https://hasura.io/events
- group: other
  title: ''
  type: WhitePapers
  url: https://hasura.io/resources
- group: start
  title: ''
  type: Login
  url: https://cloud.hasura.io/signup
- group: start
  title: ''
  type: Signup
  url: https://cloud.hasura.io/signup/new_user
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hasura.io/legal/hasura-cloud-terms-of-service
- group: learn
  title: ''
  type: Tutorials
  url: https://hasura.io/learn/
- group: operate
  title: ''
  type: FAQ
  url: https://hasura.io/learn/#learn-faq
- group: company
  title: ''
  type: AboutPage
  url: https://hasura.io/about/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hasura.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://hasura.io/changelog
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/hasura/graphql-engine
- group: build
  title: ''
  type: GitHubDiscussions
  url: https://github.com/hasura/graphql-engine/discussions
- group: build
  title: ''
  type: GitHubReleases
  url: https://github.com/hasura/graphql-engine/releases
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/hasurahq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hasura/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCZo1ciR8pZvdD3Wxp9aSNhQ
- group: other
  title: ''
  type: Reddit
  url: https://www.reddit.com/r/Hasura/
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/hasura
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hasura.io/legal/hasura-privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hasura.io/legal/website-terms-of-use
- group: operate
  title: ''
  type: Contact
  url: https://hasura.io/contact-us
- group: operate
  title: ''
  type: Help
  url: https://hasura.io/help/
- group: operate
  title: ''
  type: Community
  url: https://hasura.io/community
- group: other
  title: ''
  type: ProductPage
  url: https://hasura.io/ddn
- group: docs
  title: ''
  type: APIReference
  url: https://hasura.io/docs/2.0/api-reference/overview/
- group: docs
  title: ''
  type: Documentation
  url: https://hasura.io/docs/3.0/index/
- group: other
  title: ''
  type: CaseStudies
  url: https://hasura.io/user-stories/
- group: commercial
  title: ''
  type: Legal
  url: https://hasura.io/legal
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://hasura.io/docs/2.0/enterprise/release-notes/
- group: other
  title: ''
  type: ProductPage
  url: https://hasura.io/learn-more
- group: agent
  title: ''
  type: MCPServer
  url: https://github.com/hasura/promptql-mcp
- group: agent
  title: ''
  type: LlmsText
  url: https://hasura.io/docs/llms.txt
- group: commercial
  href: https://artifacts.apis.io/hasura/terms/hasura-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hasura-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hasura/privacy/hasura-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hasura-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hasura/compliance/hasura-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hasura-compliance.yml
- group: other
  href: https://artifacts.apis.io/hasura/eligibility/hasura-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hasura-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hasura/ai-preferences/hasura-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hasura-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hasura/data-license/hasura-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hasura-data-license.yml
created: '2025-06-10T00:00:00.000Z'
description: We've spent years perfecting products that make it effortless to access and use data.PromptQL for AIAccurate AI by continuously learning the unique context of your business.
features:
- name: Use Cases
- name: GraphQL backend
- name: Data Access Layer
- name: API gateway
finops:
- has_sources: true
  method: derived
  name: Hasura Finops
  primary_unit: active model
  service_category: ''
  slug: hasura-finops
  template: false
graphqls:
- description: The Hasura GraphQL Engine v2 provides instant realtime GraphQL APIs on your data with fine-grained access control. Supports GraphQL queries, mutations, and subscriptions at the /v1/graphql endpoint, a
  name: Hasura GraphQL API
  slug: hasura-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hasura.png
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-08-03'
name: Hasura
nav: Providers
network: true
overview: 'Hasura publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including GraphQL API, Healthz API, Metadata API, and 9 more. Tagged areas include Data Access, GraphQL, and Real-Time.


  The Hasura catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Hasura''s developer surface includes authentication, getting-started guide, CLI, support, FAQ, engineering blog, pricing, and 58 more developer resources.'
plans:
- name: Hasura Plans Pricing
  plan_count: 4
  slug: hasura-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: Hasura Rate Limits
  slug: hasura-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Hasura — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: hasura-asyncapi-spectral-rules
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.35
  coverage:
    artifact_dirs: 30
    catalog_earned: 43.8
    catalog_earned_first_party: 12.0
    catalog_gap: 71.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 11.4
    contract_quality: 54.7
    developer_ergonomics: 56.0
    discoverability: 46.7
    operational_transparency: 54.8
  previous_composite: 58.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hasura/hasura-2026-06-20T182534.png
security:
- kind: authentication
  name: Hasura Authentication
  slug: hasura-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Hasura Domain Security
  slug: hasura-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hasura Vulnerability Disclosure
  slug: hasura-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Hasura Trust Center
  slug: hasura-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: hasura
tags:
- Data Access
- GraphQL
- Real-Time
website: https://hasura.io/
---
