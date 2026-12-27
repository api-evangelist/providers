---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.sourcebooks.com/blog/
- group: auth
  href: https://artifacts.apis.io/callisto-media/security/callisto-media-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/callisto-media-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/callisto-media/well-known/callisto-media-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/callisto-media-well-known.yml
- group: agent
  href: https://artifacts.apis.io/callisto-media/llms/callisto-media-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/callisto-media-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.sourcebooks.com/callisto/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/callisto-media
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/callisto-media
- group: company
  title: ''
  type: Press
  url: https://www.prnewswire.com/news-releases/callisto-media-to-join-leading-independent-publisher-sourcebooks-301820039.html
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/callisto-media_stock/
created: '2026-08-02'
description: 'Callisto Media Inc. was a data-driven nonfiction book publisher founded in 2011 by chief executive Benjamin Wayne, operating from 1955 Broadway in Oakland, California (earlier Emeryville) and 220 West 19th Street in New York. It built a publishing model around demand signals rather than editorial instinct — mining point-of-sale data, search volume and category gaps to decide which instructional titles to commission, then matching each topic to a subject-matter author. Its primary imprint was Rockridge Press, best known for diet-, appliance- and condition-specific cookbooks and health titles, alongside the Callisto Kids line of pre-K through grade 12 workbooks, STEM, history and biography titles; the company said it had reached more than 50 million customers and ranked among the top fifteen US publishers by unit sales. It raised venture funding from 137 Ventures in 2017, then contracted sharply — cutting 35 percent of staff in July 2022 and a further 200 roles that October —
  and on 9 May 2023 its publishing assets were acquired by the independent publisher Sourcebooks in a deal funded by Penguin Random House, with Simon & Schuster Distribution Services continuing to distribute the titles. The brand now trades as Callisto Publishing, a Sourcebooks imprint: callistomedia.com 301-redirects to callistopublishing.com, which 301-redirects again to sourcebooks.com/callisto (chain verified 2026-08-02). Callisto Media is a consumer publishing business, not a software vendor, and has no public API surface. Probes on 2026-08-02 against callistomedia.com, www.callistopublishing.com and www.sourcebooks.com returned no machine-readable contract: /openapi.json, /swagger.json and /.well-known/ai-plugin.json all 404, /.well-known/agent-card.json and /.well-known/agent.json both 404 (no A2A agent card), and every other probed path answered with the Sourcebooks single-page Magento storefront shell rather than a document. There is no developer portal, no GitHub organization (callistomedia,
  callisto-media and rockridgepress all 404 on the GitHub API), no published SDK on npm or PyPI, and no llms.txt.'
image: https://web.archive.org/web/20230316111229im_/https://www.callistomedia.com/content/uploads/2018/12/logo-2.png
layout: provider
modified: '2026-10-06'
name: Callisto Media
nav: Providers
network: true
overview: 'Callisto Media is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Publishing, Book Publishing, Educational Publishing, and Children''s Books.


  Callisto Media''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.4
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/callisto-media/callisto-media-2026-08-07T162913.png
security:
- kind: domain-security
  name: Callisto Media Domain Security
  slug: callisto-media-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: callisto-media
tags:
- Company
- Publishing
- Book Publishing
- Educational Publishing
- Children's Books
- Nonfiction
- Media
- Consumer Products
- Data-Driven Publishing
- Acquired
- United States
website: https://www.sourcebooks.com/callisto/
---
