---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 9
apis:
- description: GraphQL API for managing Git repositories, branches, commits, tags, artifacts, access control lists, and repository webhooks on SourceHut.
  name: git.sr.ht GraphQL API
  slug: git-sr-ht
- description: GraphQL API for managing Mercurial repositories on SourceHut, including repository operations, webhooks, and access control.
  name: hg.sr.ht GraphQL API
  slug: hg-sr-ht
- description: GraphQL API for submitting and managing continuous integration build jobs across Linux distributions and BSDs on SourceHut.
  name: builds.sr.ht GraphQL API
  slug: builds-sr-ht
- description: GraphQL API for managing bug trackers and ticket systems for software projects on SourceHut.
  name: todo.sr.ht GraphQL API
  slug: todo-sr-ht
- description: GraphQL API for managing mailing lists and email-based code review workflows on SourceHut, powered by git send-email conventions.
  name: lists.sr.ht GraphQL API
  slug: lists-sr-ht
- description: GraphQL API for account management, OAuth 2.0 token and client administration, SSH keys, PGP keys, and user profile operations on SourceHut.
  name: meta.sr.ht GraphQL API
  slug: meta-sr-ht
- description: GraphQL API for creating and managing text pastes on SourceHut.
  name: paste.sr.ht GraphQL API
  slug: paste-sr-ht
- description: GraphQL API for creating and managing wiki and manual pages hosted on SourceHut using git-backed Markdown content.
  name: man.sr.ht GraphQL API
  slug: man-sr-ht
- description: GraphQL API for managing static web hosting on SourceHut, deploying sites to srht.site domains.
  name: pages.sr.ht GraphQL API
  slug: pages-sr-ht
artifact_total: 14
common:
- group: auth
  href: https://artifacts.apis.io/sourcehut/security/sourcehut-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sourcehut-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sourcehut.org
- group: docs
  title: ''
  type: Documentation
  url: https://man.sr.ht
- group: company
  title: ''
  type: Blog
  url: https://sourcehut.org/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://sourcehut.org/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sr.ht
- group: build
  title: ''
  type: GitHubOrg
  url: https://git.sr.ht/~sircmpwn
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/sourcehut/refs/heads/main/plans/sourcehut-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/sourcehut/refs/heads/main/rate-limits/sourcehut-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/sourcehut/refs/heads/main/finops/sourcehut-finops.yml
created: '2026-06-13'
description: Privacy-focused software development platform with GraphQL APIs for managing Git and Mercurial repositories, mailing lists, issue trackers, CI build services, wikis, paste, and static web hosting. All services expose OAuth 2.0-authenticated GraphQL endpoints with webhook support.
finops:
- has_sources: false
  method: generated
  name: SourceHut Finops
  primary_unit: ''
  service_category: ''
  slug: sourcehut-finops
  template: true
graphqls:
- description: 'Sourcehut (sr.ht) exposes GraphQL APIs for each of its services, including Git repository hosting, Mercurial hosting, continuous integration builds, issue tracking, mailing lists, account management, '
  name: Sourcehut GraphQL API
  slug: sourcehut-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sourcehut.png
layout: provider
modified: '2026-06-13'
name: SourceHut
nav: Providers
network: true
overview: 'SourceHut is listed with 9 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Version Control, Mercurial, Continuous Integration, Mailing Lists, and Issue Tracking.


  SourceHut''s developer surface includes documentation, engineering blog, pricing, and 7 more developer resources.'
plans:
- name: SourceHut Plans Pricing
  plan_count: 3
  slug: sourcehut-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 3
  name: SourceHut Rate Limits
  slug: sourcehut-rate-limits
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 25.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.8
  coverage:
    artifact_dirs: 10
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 40.2
    developer_ergonomics: 11.6
    discoverability: 71.4
    operational_transparency: 26.2
  previous_composite: 23.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sourcehut/sourcehut-2026-06-20T194223.png
security:
- kind: domain-security
  name: SourceHut Domain Security
  slug: sourcehut-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sourcehut
tags:
- Version Control
- Mercurial
- Continuous Integration
- Mailing Lists
- Issue Tracking
- Developer Tools
- Open Source
- Privacy
- GraphQL
website: https://sourcehut.org
---
