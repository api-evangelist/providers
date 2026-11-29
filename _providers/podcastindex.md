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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: PodcastIndex Agentic Access
  operation_count: 52
  slug: podcastindex-agentic-access
  summary_line: 52 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.podcastindex.org/api/1.0
  baseurl_source: declared
  description: 'Add new podcast feeds to the index. **NOTE**: To add to the index, the API Key must have write or publisher permissions.'
  name: PodcastIndex Add API
  slug: podcastindex-add-api
- baseURL: https://api.podcastindex.org/api/1.0
  baseurl_source: declared
  description: The Apple Replacement API from PodcastIndex — 2 operation(s) for apple replacement.
  name: PodcastIndex Apple Replacement API
  slug: podcastindex-apple-replacement-api
- baseURL: https://api.podcastindex.org/api/1.0
  baseurl_source: declared
  description: Categories used by the Podcast Index
  name: PodcastIndex Categories API
  slug: podcastindex-categories-api
- baseURL: https://api.podcastindex.org/api/1.0
  baseurl_source: declared
  description: Find details about one or more episodes of a podcast or podcasts.
  name: PodcastIndex Episodes API
  slug: podcastindex-episodes-api
- baseURL: https://api.podcastindex.org/api/1.0
  baseurl_source: declared
  description: Notify the index that a feed has changed
  name: PodcastIndex Hub API
  slug: podcastindex-hub-api
- baseURL: https://api.podcastindex.org/api/1.0
  baseurl_source: declared
  description: Find details about a Podcast and its feed.
  name: PodcastIndex Podcasts API
  slug: podcastindex-podcasts-api
- baseURL: https://api.podcastindex.org/api/1.0
  baseurl_source: declared
  conformant_ops: 0
  description: Find recent additions to the index
  name: PodcastIndex Recent API
  slug: podcastindex-recent-api
- baseURL: https://api.podcastindex.org/api/1.0
  baseurl_source: declared
  description: Search the index
  name: PodcastIndex Search API
  slug: podcastindex-search-api
- baseURL: https://api.podcastindex.org/api/1.0
  baseurl_source: declared
  description: The Static Data API from PodcastIndex — 11 operation(s) for static data.
  name: PodcastIndex Static Data API
  slug: podcastindex-static-data-api
- baseURL: https://api.podcastindex.org/api/1.0
  baseurl_source: declared
  description: Statistics for items in the Podcast Index
  name: PodcastIndex Stats API
  slug: podcastindex-stats-api
- baseURL: https://api.podcastindex.org/api/1.0
  baseurl_source: declared
  description: The podcast's "Value for Value" information
  name: PodcastIndex Value API
  slug: podcastindex-value-api
artifact_total: 30
collections:
- collection_type: open
  name: PodcastIndex.org Add API
  slug: open-podcastindex-add-api
- collection_type: open
  name: PodcastIndex.org Add Apple Replacement API
  slug: open-podcastindex-apple-replacement-api
- collection_type: open
  name: PodcastIndex.org Add Categories API
  slug: open-podcastindex-categories-api
- collection_type: open
  name: PodcastIndex.org Add Episodes API
  slug: open-podcastindex-episodes-api
- collection_type: open
  name: PodcastIndex.org Add Hub API
  slug: open-podcastindex-hub-api
- collection_type: open
  name: PodcastIndex.org Add Podcasts API
  slug: open-podcastindex-podcasts-api
- collection_type: open
  name: PodcastIndex.org Add Recent API
  slug: open-podcastindex-recent-api
- collection_type: open
  name: PodcastIndex.org Add Search API
  slug: open-podcastindex-search-api
- collection_type: open
  name: PodcastIndex.org Add Static Data API
  slug: open-podcastindex-static-data-api
- collection_type: open
  name: PodcastIndex.org Add Stats API
  slug: open-podcastindex-stats-api
- collection_type: open
  name: PodcastIndex.org Add Value API
  slug: open-podcastindex-value-api
- collection_type: open
  name: PodcastIndex.org API
  slug: open-podcastindex
common:
- group: commercial
  href: https://artifacts.apis.io/podcastindex/plans/podcastindex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/podcastindex-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/podcastindex/rate-limits/podcastindex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/podcastindex-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/podcastindex/finops/podcastindex-finops.yml
  title: ''
  type: FinOps
  url: finops/podcastindex-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://podcastindex.org/blog/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Podcastindex-org/docs-api/issues
- group: commercial
  title: ''
  type: License
  url: https://github.com/Podcastindex-org/docs-api/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/podcastindex/agentic-access/podcastindex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/podcastindex-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/podcastindex/security/podcastindex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/podcastindex-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/podcastindex/authentication/podcastindex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/podcastindex-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/podcast-index
- group: company
  title: ''
  type: Website
  url: https://podcastindex.org/
- group: docs
  title: ''
  type: Documentation
  url: https://podcastindex-org.github.io/docs-api/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Podcastindex-org
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Podcastindex-org/docs-api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://github.com/Podcastindex-org/legal/blob/main/TermsOfService.md
- group: commercial
  href: https://artifacts.apis.io/podcastindex/terms/podcastindex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/podcastindex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/podcastindex/eligibility/podcastindex-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/podcastindex-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/podcastindex/data-license/podcastindex-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/podcastindex-data-license.yml
created: '2025-05-02'
description: The Podcast Index (Podcast Index LLC) is a software developer focused partnership that provides tools and data to anyone who aspires to create new and exciting Podcast experiences without the heavy lifting of indexing, aggregation and data management.
finops:
- has_sources: false
  method: generated
  name: PodcastIndex Finops
  primary_unit: request
  service_category: API
  slug: podcastindex-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/podcastindex.png
layout: provider
modified: '2026-10-06'
name: PodcastIndex
nav: Providers
network: true
overview: 'PodcastIndex publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Add API, Apple Replacement API, Categories API, and 8 more. Tagged areas include Podcasts, Podcast Index, Discovery, and Open Data.


  The PodcastIndex catalog on APIs.io includes 1 Spectral governance ruleset.


  PodcastIndex''s developer surface includes engineering blog, authentication, documentation, and 15 more developer resources.'
plans:
- name: PodcastIndex Plans Pricing
  plan_count: 3
  slug: podcastindex-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 5
  name: PodcastIndex Rate Limits
  slug: podcastindex-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: PodcastIndex API Rules
  rule_count: 59
  severity_counts:
    error: 49
    hint: 0
    info: 3
    warn: 7
  slug: podcastindex-rules
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 13.3
      score: 9.8
      weight: 0.15
    - against: base
      contribution: -3.45
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.82
  coverage:
    artifact_dirs: 19
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 13.6
    contract_quality: 64.7
    developer_ergonomics: 23.8
    discoverability: 57.1
    operational_transparency: 11.9
  open_source:
    applies: true
    score: 0.0
  previous_composite: 29.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/podcastindex/podcastindex-2026-10-11T192639.png
security:
- kind: authentication
  name: PodcastIndex Authentication
  slug: podcastindex-authentication
  summary_line: apiKey · 4 schemes
- kind: domain-security
  name: PodcastIndex Domain Security
  slug: podcastindex-domain-security
  summary_line: TLSv1.3 · HSTS
slug: podcastindex
tags:
- Podcasts
- Podcast Index
- Discovery
- Open Data
website: https://podcastindex.org/
---
