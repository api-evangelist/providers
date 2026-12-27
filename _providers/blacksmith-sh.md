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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    operation_distinctiveness: na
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
  score: 21.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.blacksmith.sh
  baseurl_source: declared
  description: Drop-in faster GitHub-hosted runner replacement selected by changing the runs-on tag (e.g. blacksmith-2vcpu-ubuntu-2404). Linux/Windows jobs run in ephemeral Firecracker microVMs; x64, ARM64, and macO
  name: Blacksmith GitHub Actions Runners
  slug: github-actions-runners
- baseURL: https://app.blacksmith.sh
  baseurl_source: declared
  description: Accelerated Docker image builds via Blacksmith's BuildKit and the useblacksmith/build-push-action and useblacksmith/setup-docker-builder GitHub Actions, reusing cached layers on sticky disks to rebuil
  name: Blacksmith Docker Builds
  slug: docker-builds
- baseURL: https://app.blacksmith.sh
  baseurl_source: declared
  description: Co-located CI cache that transparently backs official GitHub and popular third-party cache actions (e.g. actions/cache, useblacksmith/cache) at roughly 400MB/s, plus Sticky Disks, container init pre-h
  name: Blacksmith Cache
  slug: cache
- description: Command-line interface (beta) that lets coding agents run CI against local changes instantly - blacksmith testbox warmup/run/status dispatch a workflow to a warm microVM, rsync local changes, and exec
  name: Blacksmith Testbox CLI
  slug: testbox-cli
- description: 'Web dashboard at app.blacksmith.sh for organization setup, runner and cache management, and observability - CI analytics, run history, logs, machine metrics, monitors, SSH access, and test analytics. '
  name: Blacksmith Dashboard and Observability
  slug: dashboard
artifact_total: 13
collections:
- collection_type: open
  name: Blacksmith
  slug: open-blacksmith-sh
common:
- group: auth
  href: https://artifacts.apis.io/blacksmith-sh/security/blacksmith-sh-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/blacksmith-sh-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/blacksmith-sh/security/blacksmith-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blacksmith-sh-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/blacksmith-sh/authentication/blacksmith-sh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blacksmith-sh-authentication.yml
- group: auth
  href: https://artifacts.apis.io/blacksmith-sh/scopes/blacksmith-sh-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/blacksmith-sh-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/useblacksmith
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/useblacksmith
- group: company
  title: ''
  type: Website
  url: https://www.blacksmith.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.blacksmith.sh
- group: start
  title: ''
  type: Console
  url: https://app.blacksmith.sh
- group: operate
  title: ''
  type: Status
  url: https://status.blacksmith.sh
- group: commercial
  href: https://artifacts.apis.io/blacksmith-sh/plans/blacksmith-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blacksmith-sh-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/blacksmith-sh/rate-limits/blacksmith-sh-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blacksmith-sh-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/blacksmith-sh/finops/blacksmith-sh-finops.yml
  title: ''
  type: FinOps
  url: finops/blacksmith-sh-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.blacksmith.sh/blog
- group: other
  href: https://artifacts.apis.io/blacksmith-sh/compliance/blacksmith-sh-compliance.yml
  title: ''
  type: Attestations
  url: compliance/blacksmith-sh-compliance.yml
created: '2026-06-20'
description: Blacksmith runs your GitHub Actions up to 2x faster at half the cost on a fleet of modern gaming-CPU bare metal, booting ephemeral Firecracker microVMs in under three seconds. It is a drop-in replacement integrated as a GitHub App and selected via runs-on runner tags, with a co-located CI cache, 40x faster Docker layer caching, sticky disks, an observability dashboard, and a Testbox CLI. Blacksmith does not publish a general-purpose public REST API - integration is GitHub-App, YAML runner-tag, and GitHub Actions based.
finops:
- has_sources: true
  method: generated
  name: Blacksmith Finops
  primary_unit: ''
  service_category: Developer Tools
  slug: blacksmith-sh-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blacksmith-sh.png
layout: provider
modified: '2026-06-20'
name: Blacksmith
nav: Providers
network: true
overview: 'Blacksmith publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including GitHub Actions Runners, Docker Builds, Cache, and 2 more. Tagged areas include CI/CD, GitHub Actions, Runners, Caching, and Docker.


  Blacksmith''s developer surface includes authentication, documentation, developer console, status page, engineering blog, and 10 more developer resources.'
plans:
- name: Blacksmith Plans Pricing
  plan_count: 4
  slug: blacksmith-sh-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 4
  name: Blacksmith Rate Limits
  slug: blacksmith-sh-rate-limits
scopes:
- name: Blacksmith Scopes
  scope_count: 0
  slug: blacksmith-sh-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 27.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.33
  coverage:
    artifact_dirs: 16
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 35.8
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 16.7
  previous_composite: 28.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/blacksmith-sh/blacksmith-sh-2026-06-20T173338.png
security:
- kind: authentication
  name: Blacksmith Authentication
  slug: blacksmith-sh-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Blacksmith Domain Security
  slug: blacksmith-sh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Blacksmith Trust Center
  slug: blacksmith-sh-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: blacksmith-sh
tags:
- CI/CD
- GitHub Actions
- Runners
- Caching
- Docker
- Developer Tools
website: https://www.blacksmith.sh/
---
