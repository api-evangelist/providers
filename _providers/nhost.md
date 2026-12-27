---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 1
  name: Nhost Agentic Access
  operation_count: 58
  slug: nhost-agentic-access
  summary_line: 58 operations · 38 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: Instant, real-time GraphQL API auto-generated from PostgreSQL database schemas via Hasura. Supports queries, mutations, and live subscriptions with row- and column-level role-based access control.
  name: Nhost GraphQL API
  slug: nhost-graphql-api
- description: Deploy JavaScript and TypeScript serverless functions as HTTP API endpoints for webhooks, event triggers, and custom backend logic. Each file in the functions directory becomes an endpoint, auto-deplo
  name: Nhost Serverless Functions API
  slug: nhost-serverless-functions-api
- description: AI toolkit providing GraphQL-based assistant management, auto-embeddings, session handling, and file stores. Enables developers to turn any Nhost project into an agentic service with built-in vector s
  name: Nhost AI API
  slug: nhost-ai-api
- baseURL: https://{subdomain}.nhost.run/v1/graphql
  baseurl_source: declared
  description: User authentication operations including sign-in, sign-up, and various authentication methods (email/password, passwordless, OAuth, WebAuthn, MFA)
  name: Nhost Authentication API
  slug: nhost-authentication-api
- baseURL: https://{subdomain}.nhost.run/v1/graphql
  baseurl_source: declared
  description: API documentation
  name: Nhost Documentation API
  slug: nhost-documentation-api
- baseURL: https://{subdomain}.nhost.run/v1/graphql
  baseurl_source: declared
  description: These operations are not intended to be used directly by clients and should be excluded from client SDKs
  name: Nhost Excludeme API
  slug: nhost-excludeme-api
- baseURL: https://{subdomain}.nhost.run/v1/graphql
  baseurl_source: declared
  description: File management operations
  name: Nhost Files API
  slug: nhost-files-api
- baseURL: https://{subdomain}.nhost.run/v1/graphql
  baseurl_source: declared
  description: Administrative operations
  name: Nhost Operations API
  slug: nhost-operations-api
- baseURL: https://{subdomain}.nhost.run/v1/graphql
  baseurl_source: declared
  description: Security-related operations including Personal Access Tokens, WebAuthn management, account elevation, and account linking
  name: Nhost Security API
  slug: nhost-security-api
- baseURL: https://{subdomain}.nhost.run/v1/graphql
  baseurl_source: declared
  description: Session management operations including token refresh, verification, and sign-out
  name: Nhost Session API
  slug: nhost-session-api
- baseURL: https://{subdomain}.nhost.run/v1/graphql
  baseurl_source: declared
  description: Storage operations and presigned URLs
  name: Nhost Storage API
  slug: nhost-storage-api
- baseURL: https://{subdomain}.nhost.run/v1/graphql
  baseurl_source: declared
  description: System operations including health checks, service version, and public key endpoints
  name: Nhost System API
  slug: nhost-system-api
- baseURL: https://{subdomain}.nhost.run/v1/graphql
  baseurl_source: declared
  description: User profile and account management operations including email/password changes, MFA configuration, and profile updates
  name: Nhost User API
  slug: nhost-user-api
- baseURL: https://{subdomain}.nhost.run/v1/graphql
  baseurl_source: declared
  description: Email and ticket verification operations for confirming user actions
  name: Nhost Verification API
  slug: nhost-verification-api
artifact_total: 43
collections:
- collection_type: open
  name: Nhost authentication API
  slug: open-nhost-authentication-api
- collection_type: open
  name: Nhost authentication documentation API
  slug: open-nhost-documentation-api
- collection_type: open
  name: Nhost authentication excludeme API
  slug: open-nhost-excludeme-api
- collection_type: open
  name: Nhost authentication files API
  slug: open-nhost-files-api
- collection_type: open
  name: Nhost authentication operations API
  slug: open-nhost-operations-api
- collection_type: open
  name: Nhost authentication security API
  slug: open-nhost-security-api
- collection_type: open
  name: Nhost authentication session API
  slug: open-nhost-session-api
- collection_type: open
  name: Nhost authentication storage API
  slug: open-nhost-storage-api
- collection_type: open
  name: Nhost authentication system API
  slug: open-nhost-system-api
- collection_type: open
  name: Nhost authentication user API
  slug: open-nhost-user-api
- collection_type: open
  name: Nhost authentication verification API
  slug: open-nhost-verification-api
common:
- group: other
  href: https://artifacts.apis.io/nhost/capabilities/nhost-capability-edges.yml
  title: Nhost Business Capability Map
  type: CapabilityMap
  url: capabilities/nhost-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nhost/agentic-access/nhost-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nhost-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nhost/security/nhost-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nhost-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nhost/security/nhost-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nhost-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nhost/security/nhost-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nhost-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nhost/authentication/nhost-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nhost-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://nhost.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nhost.io/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/nhost
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nhost
- group: company
  title: ''
  type: Blog
  url: https://nhost.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://nhost.io/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nhost.io/
- group: other
  title: ''
  type: X
  url: https://twitter.com/nhost
- group: commercial
  href: https://artifacts.apis.io/nhost/plans/nhost-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nhost-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nhost/rate-limits/nhost-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nhost-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nhost/finops/nhost-finops.yml
  title: ''
  type: FinOps
  url: finops/nhost-finops.yml
- group: design
  href: https://artifacts.apis.io/nhost/vocabulary/nhost-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nhost-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nhost/json-ld/nhost-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/nhost-context.jsonld
- group: other
  href: https://artifacts.apis.io/nhost/compliance/nhost-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nhost-compliance.yml
created: '2026-06-12'
description: Nhost is an open-source Firebase alternative that provides a fully managed backend platform built on PostgreSQL, GraphQL, and modern open-source tools. Developers get instant REST and GraphQL APIs auto-generated from their database schema, along with authentication supporting email/password, OAuth, magic links, WebAuthn, and one-time passwords. The platform includes S3- compatible file storage with CDN delivery and image transformation, serverless functions deployable as HTTP endpoints, and real-time GraphQL subscriptions. Nhost also offers a local development CLI, GitHub-based automated deployments, an AI toolkit with auto-embeddings and assistants, and managed container services—enabling teams to launch production-ready backends without infrastructure management.
examples:
- key_count: 4
  name: Nhost Auth Signin Example
  slug: nhost-auth-signin-example
- key_count: 4
  name: Nhost Storage Upload Example
  slug: nhost-storage-upload-example
- key_count: 4
  name: Nhost Token Refresh Example
  slug: nhost-token-refresh-example
finops:
- has_sources: false
  method: generated
  name: Nhost Finops
  primary_unit: ''
  service_category: ''
  slug: nhost-finops
  template: true
graphqls:
- description: Nhost provides an instant, auto-generated GraphQL API powered by Hasura GraphQL Engine running on top of PostgreSQL. Every Nhost project receives a dedicated GraphQL endpoint at `https://{subdomain}.h
  name: Nhost GraphQL API
  slug: nhost-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nhost.png
json_schemas:
- name: ErrorResponse
  property_count: 3
  slug: nhost-error-response
- name: FileMetadata
  property_count: 10
  slug: nhost-file-metadata
- name: Session
  property_count: 5
  slug: nhost-session
jsonld:
- class_count: 14
  name: Nhost Context
  property_count: 4
  slug: nhost-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.nhost.io over HTTP.
  name: Nhost MCP Server
  slug: nhost
modified: '2026-06-12'
name: Nhost
nav: Providers
network: true
overview: 'Nhost publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Authentication API, Documentation API, Excludeme API, and 11 more. Tagged areas include GraphQL, PostgreSQL, Authentication, File Storage, and Serverless Functions.


  The Nhost catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nhost''s developer surface includes authentication, documentation, engineering blog, pricing, and 16 more developer resources.'
plans:
- name: Nhost Plans Pricing
  plan_count: 4
  slug: nhost-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Nhost Rate Limits
  slug: nhost-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Nhost — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: nhost-jsonschema-spectral-rules
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 37.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.95
  coverage:
    artifact_dirs: 25
    catalog_earned: 52.5
    catalog_earned_first_party: 0.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 62.5
    developer_ergonomics: 23.3
    discoverability: 68.3
    operational_transparency: 26.2
  previous_composite: 40.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/nhost/nhost-2026-06-20T190311.png
security:
- kind: authentication
  name: Nhost Authentication
  slug: nhost-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Nhost Domain Security
  slug: nhost-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nhost Vulnerability Disclosure
  slug: nhost-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Nhost Trust Center
  slug: nhost-trust-center
  summary_line: SOC 2
slug: nhost
tags:
- GraphQL
- PostgreSQL
- Authentication
- File Storage
- Serverless Functions
- Real-Time
- Open Source
- Firebase Alternative
- Backend-as-a-Service
- Passwordless
website: https://nhost.io/
---
