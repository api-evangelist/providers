---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Riven Deploy provides a platform API for managing deployments, projects, and resources. Documentation is available at the developer docs site.
  name: Riven Deploy API
  slug: riven-deploy-api
- description: 'Riven Deploy API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Riven Deploy API
  slug: rivendeploy-com-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/rivendeploy-com/plans/rivendeploy-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rivendeploy-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rivendeploy-com/rules/rivendeploy-com-rules.yml
  title: ''
  type: Spectral
  url: rules/rivendeploy-com-rules.yml
- group: design
  href: https://artifacts.apis.io/rivendeploy-com/vocabulary/rivendeploy-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rivendeploy-com-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/rivendeploy-com/cli/rivendeploy-com-cli.yml
  title: ''
  type: CLI
  url: cli/rivendeploy-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/rivendeploy-com/changelog/rivendeploy-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rivendeploy-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/rivendeploy-com/authentication/rivendeploy-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rivendeploy-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/rivendeploy-com/conformance/rivendeploy-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rivendeploy-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rivendeploy-com/llms/rivendeploy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rivendeploy-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/rivendeploy-com/well-known/rivendeploy-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rivendeploy-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/rivendeploy-com/hosts/rivendeploy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rivendeploy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rivendeploy-com/vendors/rivendeploy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rivendeploy-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.rivendeploy.com/auth/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/riven-deploy
- group: operate
  title: ''
  type: ChangeLog
  url: https://rivendeploy.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://rivendeploy.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/rivendeploy-com/security/rivendeploy-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rivendeploy-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/rivendeploy-com/security/rivendeploy-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rivendeploy-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rivendeploy-com/security/rivendeploy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rivendeploy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rivendeploy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://rivendeploy.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://rivendeploy.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://rivendeploy.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rivendeploy.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rivendeploy.com/legal/terms-conditions
- group: operate
  title: ''
  type: Contact
  url: https://rivendeploy.com/contact-us
- group: company
  title: ''
  type: About
  url: https://rivendeploy.com/about-us
- group: auth
  title: ''
  type: Security
  url: https://rivendeploy.com/security
coverage:
  checked: '2026-11-23'
  detail: Documentation pages are HTML without any published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://rivendeploy.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Riven Deploy is an India‑first platform for deploying web applications. It offers Git‑push hosting for frameworks such as Next.js, Django, Express and FastAPI, with managed databases like Postgres, MySQL, MongoDB and Valkey, team workspaces, UPI billing and data residency in India. The service targets developers seeking a local alternative to global PaaS providers, providing easy scaling, RBAC, and compliance with Indian regulations.
image: https://rivendeploy.com/og/og-image.png
layout: provider
modified: '2026-11-23'
name: Riven Deploy
nav: Providers
network: true
overview: 'Riven Deploy is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Platform, Platform-as-a-Service, India, Deployment, and Cloud.


  The Riven Deploy catalog on APIs.io includes 1 Spectral governance ruleset.


  Riven Deploy''s developer surface includes CLI, changelog, authentication, getting-started guide, documentation, pricing, engineering blog, and 20 more developer resources.'
plans:
- name: Riven Deploy Plans Pricing
  plan_count: 6
  slug: rivendeploy-com-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: Riven Deploy API Rules
  rule_count: 21
  severity_counts:
    error: 19
    hint: 0
    info: 1
    warn: 1
  slug: rivendeploy-com-rules
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    base: 37.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.0
  coverage:
    artifact_dirs: 19
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 44.2
    discoverability: 64.3
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Riven Deploy Authentication
  slug: rivendeploy-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Riven Deploy Domain Security
  slug: rivendeploy-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Riven Deploy Vulnerability Disclosure
  slug: rivendeploy-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Riven Deploy Trust Center
  slug: rivendeploy-com-trust-center
  summary_line: trust center published
slug: rivendeploy-com
tags:
- Platform
- Platform-as-a-Service
- India
- Deployment
- Cloud
website: https://rivendeploy.com/
---
