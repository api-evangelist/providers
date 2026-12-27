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
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
  score: 21.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: GitLab Container Registry Agentic Access
  operation_count: 8
  slug: gitlab-container-registry-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 1
apis:
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Container registry repositories
  name: GitLab Container Registry Repositories API
  slug: gitlab-container-registry-repositories-api
- baseURL: https://gitlab.com/api/v4
  baseurl_source: declared
  description: Container image tags
  name: GitLab Container Registry Tags API
  slug: gitlab-container-registry-tags-api
artifact_total: 15
collections:
- collection_type: open
  name: GitLab Container Registry Repositories API
  slug: open-gitlab-container-registry-repositories-api
- collection_type: open
  name: GitLab Container Registry Repositories Tags API
  slug: open-gitlab-container-registry-tags-api
- collection_type: open
  name: GitLab Container Registry API
  slug: open-gitlab-container-registry
common:
- group: commercial
  href: https://artifacts.apis.io/gitlab-container-registry/plans/gitlab-container-registry-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gitlab-container-registry-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gitlab-container-registry/rate-limits/gitlab-container-registry-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gitlab-container-registry-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gitlab-container-registry/finops/gitlab-container-registry-finops.yml
  title: ''
  type: FinOps
  url: finops/gitlab-container-registry-finops.yml
- group: other
  href: https://artifacts.apis.io/gitlab-container-registry/capabilities/gitlab-container-registry-capability-edges.yml
  title: GitLab Container Registry Business Capability Map
  type: CapabilityMap
  url: capabilities/gitlab-container-registry-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gitlab-container-registry/agentic-access/gitlab-container-registry-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gitlab-container-registry-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gitlab-container-registry/security/gitlab-container-registry-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gitlab-container-registry-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gitlab-container-registry/security/gitlab-container-registry-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gitlab-container-registry-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gitlab-container-registry/security/gitlab-container-registry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gitlab-container-registry-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gitlab-container-registry/authentication/gitlab-container-registry-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gitlab-container-registry-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gitlab-container-registry/scopes/gitlab-container-registry-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gitlab-container-registry-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://docs.gitlab.com/user/packages/container_registry/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gitlab.com/user/packages/container_registry/
- group: docs
  title: ''
  type: API Documentation
  url: https://docs.gitlab.com/api/container_registry/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://gitlab.com/gitlab-org
- group: commercial
  title: ''
  type: Pricing
  url: https://about.gitlab.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gitlab.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.gitlab.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://about.gitlab.com/atom.xml
created: '2026-03-26'
description: GitLab Container Registry is a built-in container registry that allows users to store Docker images alongside their code in GitLab repositories. It exposes a REST API for managing image repositories, tags, and cleanup policies.
finops:
- has_sources: false
  method: generated
  name: GitLab Container Registry Finops
  primary_unit: request
  service_category: API
  slug: gitlab-container-registry-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gitlab-container-registry.png
layout: provider
modified: '2026-05-19'
name: GitLab Container Registry
nav: Providers
network: true
overview: 'GitLab Container Registry publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Repositories API and Tags API. Tagged areas include Container Images, Containers, GitLab, and Registry.


  The GitLab Container Registry catalog on APIs.io includes 1 Spectral governance ruleset.


  GitLab Container Registry''s developer surface includes authentication, documentation, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: GitLab Container Registry Plans Pricing
  plan_count: 3
  slug: gitlab-container-registry-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 5
  name: GitLab Container Registry Rate Limits
  slug: gitlab-container-registry-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 0
  extends: []
  name: GitLab Container Registry API Rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: gitlab-container-registry-rules
scopes:
- name: GitLab Container Registry Scopes
  scope_count: 1
  slug: gitlab-container-registry-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 15.1
      score: 33.9
      weight: 0.15
    base: 33.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.19
  coverage:
    artifact_dirs: 18
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 48.0
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 35.7
  previous_composite: 36.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/gitlab-container-registry/gitlab-container-registry-2026-06-20T181850.png
security:
- kind: authentication
  name: GitLab Container Registry Authentication
  slug: gitlab-container-registry-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: GitLab Container Registry Domain Security
  slug: gitlab-container-registry-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GitLab Container Registry Vulnerability Disclosure
  slug: gitlab-container-registry-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: GitLab Container Registry Trust Center
  slug: gitlab-container-registry-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, GDPR, CSA STAR
slug: gitlab-container-registry
tags:
- Container Images
- Containers
- GitLab
- Registry
website: https://docs.gitlab.com/user/packages/container_registry/
---
