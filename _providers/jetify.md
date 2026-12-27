---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://search.devbox.sh/v2
  baseurl_source: declared
  description: The Pkg API from Jetify — 1 operation(s) for pkg.
  name: Jetify Pkg API
  phrasing_intents:
  - id: getPackage
    intent: Get information about a Nix package
    question: What releases, platforms and outputs does a Nix package have?
  phrasing_ops: 1
  slug: jetify-pkg-api
- baseURL: https://search.devbox.sh/v2
  baseurl_source: declared
  description: The Resolve API from Jetify — 1 operation(s) for resolve.
  name: Jetify Resolve API
  phrasing_intents:
  - id: resolvePackageVersion
    intent: Resolve a package version to flake installables
    question: Which flake installable does a Nix package version resolve to?
  phrasing_ops: 1
  slug: jetify-resolve-api
- baseURL: https://search.devbox.sh/v2
  baseurl_source: declared
  description: The Search API from Jetify — 1 operation(s) for search.
  name: Jetify Search API
  phrasing_intents:
  - id: searchPackages
    intent: Search the Nixpkgs package repository
    question: How do I find a Nix package by name or description?
  phrasing_ops: 1
  slug: jetify-search-api
artifact_total: 13
collections:
- collection_type: open
  name: Nixhub Pkg API
  slug: open-jetify-pkg-api
- collection_type: open
  name: Nixhub Pkg Resolve API
  slug: open-jetify-resolve-api
- collection_type: open
  name: Nixhub Pkg Search API
  slug: open-jetify-search-api
common:
- group: other
  href: https://artifacts.apis.io/jetify/capabilities/jetify-capability-edges.yml
  title: Jetify Business Capability Map
  type: CapabilityMap
  url: capabilities/jetify-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/jetify/plans/jetify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jetify-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/jetify/overlays/jetify-nixhub-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/jetify-nixhub-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.jetify.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.jetify.com/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://www.jetify.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://www.jetify.com/docs/nixhub/
- group: company
  title: ''
  type: Blog
  url: https://www.jetify.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jetify-com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.jetify.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://cloud.jetify.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jetify.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jetify.com/legal/privacy
- group: build
  href: https://artifacts.apis.io/jetify/packages/jetify-packages.yml
  title: ''
  type: SDKs
  url: packages/jetify-packages.yml
- group: build
  href: https://artifacts.apis.io/jetify/packages/jetify-packages.yml
  title: ''
  type: Packages
  url: packages/jetify-packages.yml
- group: build
  href: https://artifacts.apis.io/jetify/cli/jetify-cli.yml
  title: ''
  type: CLI
  url: cli/jetify-cli.yml
- group: agent
  href: https://artifacts.apis.io/jetify/llms/jetify-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jetify-llms.txt
- group: agent
  href: https://artifacts.apis.io/jetify/well-known/jetify-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jetify-well-known.yml
- group: auth
  href: https://artifacts.apis.io/jetify/security/jetify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jetify-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/jetify/authentication/jetify-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jetify-authentication.yml
- group: design
  href: https://artifacts.apis.io/jetify/conventions/jetify-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jetify-conventions.yml
- group: design
  href: https://artifacts.apis.io/jetify/conventions/jetify-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/jetify-conventions.yml
- group: design
  href: https://artifacts.apis.io/jetify/lifecycle/jetify-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/jetify-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/jetify/lifecycle/jetify-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/jetify-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/jetify/conformance/jetify-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jetify-conformance.yml
- group: design
  href: https://artifacts.apis.io/jetify/errors/jetify-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jetify-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jetify/data-model/jetify-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jetify-data-model.yml
- group: agent
  href: https://artifacts.apis.io/jetify/mcp/jetify-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/jetify-mcp.yml
- group: agent
  href: https://artifacts.apis.io/jetify/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/jetify/terms/jetify-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jetify-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jetify/privacy/jetify-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jetify-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jetify/eligibility/jetify-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jetify-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/jetify/ai-preferences/jetify-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/jetify-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/jetify/data-license/jetify-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jetify-data-license.yml
created: '2026-07-17'
description: Jetify builds developer tooling for reproducible environments and package management, backed by the Nix ecosystem. Its open-source Devbox CLI creates instant, isolated, predictable development shells; Jetify Cloud adds team secrets management, a private Nix package cache, and deployments; Nixhub indexes over one million package versions across 100,000+ Nix packages and exposes a free, public REST API for searching and resolving them; and Testpilot is an AI agent for autonomous end-to-end testing. Jetify is backed by GV and Homebrew. This profile was enriched by the API Evangelist pipeline from Jetify's public docs, npm/Go registries, and live API probes.
finops:
- has_sources: true
  method: derived
  name: Jetify Finops
  primary_unit: gb
  service_category: ''
  slug: jetify-finops
  template: false
image: https://avatars.githubusercontent.com/u/65328393?v=4
layout: provider
modified: '2026-07-19'
name: Jetify
nav: Providers
network: true
overview: 'Jetify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Pkg API, Resolve API, and Search API. Tagged areas include Company, Enterprise, Developer Tools, Nix, and Package Management.


  The Jetify catalog on APIs.io includes 1 Spectral governance ruleset.


  Jetify''s developer surface includes documentation, API reference, engineering blog, pricing, signup flow, CLI, authentication, and 27 more developer resources.'
plans:
- name: Jetify Plans Pricing
  plan_count: 7
  slug: jetify-plans-pricing
- name: Jetify Price Estimates
  plan_count: 0
  slug: jetify-price-estimates
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Jetify API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: jetify-rules
score:
  band: developing
  composite: 49.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 48.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.46
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 50.7
    developer_ergonomics: 41.3
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 49.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/jetify/jetify-2026-07-25T223137.png
security:
- kind: authentication
  name: Jetify Authentication
  slug: jetify-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Jetify Domain Security
  slug: jetify-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: jetify-resolve-nix-package
  slug: jetify-resolve-package
  url: https://artifacts.apis.io/jetify/skills/jetify-resolve-package.md
slug: jetify
tags:
- Company
- Enterprise
- Developer Tools
- Nix
- Package Management
- Developer Environments
- Reproducible Builds
- CLI
- Search
website: https://www.jetify.com
---
