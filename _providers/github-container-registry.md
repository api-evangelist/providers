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
  - rate-limits
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.7
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: GitHub Container Registry Agentic Access
  operation_count: 42
  slug: github-container-registry-agentic-access
  summary_line: 42 operations · 19 acting
api_count: 2
apis:
- baseURL: https://api.github.com
  baseurl_source: declared
  description: The merge-queue API from GitHub Container Registry — 0 operation(s) for merge-queue.
  name: GitHub Container Registry Merge Queue API
  slug: github-container-registry-merge-queue-api
- baseURL: https://api.github.com
  baseurl_source: declared
  description: Manage packages for authenticated users and organizations.
  name: GitHub Container Registry Packages API
  slug: github-container-registry-packages-api
- baseURL: https://api.github.com
  baseurl_source: declared
  description: Manage container packages owned by an organization
  name: GitHub Container Registry Organization Packages API
  slug: github-container-registry-organization-packages-api
- baseURL: https://api.github.com
  baseurl_source: declared
  description: View packages owned by a user
  name: GitHub Container Registry User Namespace Packages API
  slug: github-container-registry-user-namespace-packages-api
- baseURL: https://api.github.com
  baseurl_source: declared
  description: Manage container packages owned by the authenticated user
  name: GitHub Container Registry User Packages API
  slug: github-container-registry-user-packages-api
artifact_total: 19
asyncapis:
- description: ''
  name: Github Container Registry Webhooks
  slug: github-container-registry-webhooks
collections:
- collection_type: open
  name: GitHub Container Registry Organization Packages API
  slug: open-github-container-registry-organization-packages-api
- collection_type: open
  name: GitHub Container Registry Organization Packages User Namespace Packages API
  slug: open-github-container-registry-user-namespace-packages-api
- collection_type: open
  name: GitHub Container Registry Organization Packages User Packages API
  slug: open-github-container-registry-user-packages-api
- collection_type: open
  name: GitHub Container Registry API
  slug: open-github-container-registry
common:
- group: design
  href: https://artifacts.apis.io/github-container-registry/json-ld/github-container-registry-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/github-container-registry-context.jsonld
- group: design
  href: https://artifacts.apis.io/github-container-registry/asyncapi/github-container-registry-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/github-container-registry-webhooks.yml
- group: design
  href: https://artifacts.apis.io/github-container-registry/data-model/github-container-registry-data-model.yml
  title: ''
  type: DataModel
  url: data-model/github-container-registry-data-model.yml
- group: design
  href: https://artifacts.apis.io/github-container-registry/errors/github-container-registry-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/github-container-registry-problem-types.yml
- group: design
  href: https://artifacts.apis.io/github-container-registry/rules/github-container-registry-rules.yml
  title: ''
  type: Spectral
  url: rules/github-container-registry-rules.yml
- group: design
  href: https://artifacts.apis.io/github-container-registry/vocabulary/github-container-registry-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/github-container-registry-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/github-container-registry/conventions/github-container-registry-conventions.yml
  title: ''
  type: Conventions
  url: conventions/github-container-registry-conventions.yml
- group: design
  href: https://artifacts.apis.io/github-container-registry/lifecycle/github-container-registry-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/github-container-registry-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/github-container-registry/conformance/github-container-registry-conformance.yml
  title: ''
  type: Conformance
  url: conformance/github-container-registry-conformance.yml
- group: auth
  href: https://artifacts.apis.io/github-container-registry/well-known/github-container-registry-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/github-container-registry-www-security.txt
- group: agent
  href: https://artifacts.apis.io/github-container-registry/well-known/github-container-registry-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/github-container-registry-well-known.yml
- group: other
  href: https://artifacts.apis.io/github-container-registry/hosts/github-container-registry-hosts.yml
  title: ''
  type: Hosts
  url: hosts/github-container-registry-hosts.yml
- group: build
  href: https://artifacts.apis.io/github-container-registry/integrations/github-container-registry-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/github-container-registry-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/github-container-registry/vendors/github-container-registry-vendors.yml
  title: ''
  type: Vendors
  url: vendors/github-container-registry-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/github-container-registry/plans/github-container-registry-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/github-container-registry-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/github-container-registry/rate-limits/github-container-registry-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/github-container-registry-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/github-container-registry/finops/github-container-registry-finops.yml
  title: ''
  type: FinOps
  url: finops/github-container-registry-finops.yml
- group: agent
  href: https://artifacts.apis.io/github-container-registry/agentic-access/github-container-registry-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/github-container-registry-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/github-container-registry/authentication/github-container-registry-authentication.yml
  title: ''
  type: Authentication
  url: authentication/github-container-registry-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://docs.github.com/en/packages
- group: docs
  title: ''
  type: Documentation
  url: https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/github
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.github.com/en/billing/managing-billing-for-github-packages/about-billing-for-github-packages
- group: company
  title: ''
  type: Blog
  url: https://github.blog/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.githubstatus.com/
- group: start
  title: ''
  type: Signup
  url: https://github.com/signup
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.github.com/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.github.com/en/site-policy/github-terms/github-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement
- group: operate
  title: ''
  type: Support
  url: https://support.github.com/
- group: operate
  title: ''
  type: Roadmap
  url: https://github.com/github/roadmap
- group: docs
  title: ''
  type: APIReference
  url: https://docs.github.com/en/rest/packages/packages
- group: commercial
  href: https://artifacts.apis.io/github-container-registry/terms/github-container-registry-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/github-container-registry-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/github-container-registry/privacy/github-container-registry-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/github-container-registry-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/github-container-registry/eligibility/github-container-registry-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/github-container-registry-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/github-container-registry/ai-preferences/github-container-registry-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/github-container-registry-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/github-container-registry/data-license/github-container-registry-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/github-container-registry-data-license.yml
created: '2026-03-26'
description: GitHub Container Registry stores container images within your GitHub organization or personal account, allows you to associate images with repositories, and provides fine-grained permissions for managing access. It supports Docker and OCI image formats and is integrated with GitHub Actions for automated workflows.
finops:
- has_sources: true
  method: derived
  name: GitHub Container Registry Finops
  primary_unit: ''
  service_category: ''
  slug: github-container-registry-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/github-container-registry.png
json_schemas:
- name: Package
  property_count: 11
  slug: github-container-registry-package
- name: Package Version
  property_count: 11
  slug: github-container-registry-package-version
jsonld:
- class_count: 8
  name: Github Container Registry Context
  property_count: 127
  slug: github-container-registry-context
layout: provider
modified: '2026-11-04'
name: GitHub Container Registry
nav: Providers
network: true
overview: 'GitHub Container Registry publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Merge Queue API, Packages API, Organization Packages API, and 2 more. Tagged areas include Container Images, Containers, GitHub, Packages, and Registry.


  The GitHub Container Registry catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  GitHub Container Registry''s developer surface includes authentication, documentation, getting-started guide, pricing, engineering blog, signup flow, support, and 31 more developer resources.'
plans:
- name: GitHub Container Registry Plans Pricing
  plan_count: 5
  slug: github-container-registry-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 6
  name: GitHub Container Registry Rate Limits
  slug: github-container-registry-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 0
  extends: []
  name: GitHub Container Registry API Rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: github-container-registry-rules
score:
  band: strong
  composite: 61.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.63
  coverage:
    artifact_dirs: 39
    catalog_earned: 82.3
    catalog_earned_first_party: 24.0
    catalog_gap: 32.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 69.5
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 69.0
  previous_composite: 61.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/github-container-registry/github-container-registry-2026-06-20T181838.png
security:
- kind: authentication
  name: GitHub Container Registry Authentication
  slug: github-container-registry-authentication
  summary_line: http · 1 scheme
slug: github-container-registry
tags:
- Container Images
- Containers
- GitHub
- Packages
- Registry
- OCI
- Docker
---
