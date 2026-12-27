---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Beautiful Soup 4 is a Python library providing a parse tree API for HTML and XML documents. It exposes Tag, NavigableString, BeautifulSoup, and Comment objects with navigation methods (find, find_all,
  name: Beautiful Soup
  slug: beautiful-soup
artifact_total: 23
common:
- group: commercial
  href: https://artifacts.apis.io/beautiful-soup/plans/beautiful-soup-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/beautiful-soup-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/beautiful-soup/rate-limits/beautiful-soup-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/beautiful-soup-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/beautiful-soup/finops/beautiful-soup-finops.yml
  title: ''
  type: FinOps
  url: finops/beautiful-soup-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.crummy.com/atom.xml
- group: auth
  href: https://artifacts.apis.io/beautiful-soup/security/beautiful-soup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beautiful-soup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.crummy.com/software/BeautifulSoup/
- group: docs
  title: ''
  type: Documentation
  url: https://www.crummy.com/software/BeautifulSoup/bs4/doc/
- group: build
  title: PyPI Package
  type: SDKs
  url: https://pypi.org/project/beautifulsoup4/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://bazaar.launchpad.net/~leonardr/beautifulsoup/bs4
- group: operate
  title: ''
  type: ChangeLog
  url: https://bazaar.launchpad.net/~leonardr/beautifulsoup/bs4/view/head:/CHANGELOG
created: '2026-03-29'
description: Beautiful Soup is a Python library for pulling data out of HTML and XML files, widely used for web scraping and screen scraping tasks. It provides a parse tree API with simple methods for navigating, searching, and modifying parsed HTML/XML documents. Beautiful Soup automatically handles encoding, supports multiple parsers (html.parser, lxml, html5lib), and integrates with CSS selectors via the Soup Sieve library. Current stable version is 4.14.3.
features:
- description: Supports html.parser (built-in), lxml (fast), and html5lib (browser-like) parsers for flexible HTML/XML parsing.
  name: Multi-Parser Support
- description: Full CSS4 selector support via the Soup Sieve library for familiar CSS-based element selection.
  name: CSS Selector Support
- description: Rich API for navigating the parse tree upward, downward, and sideways including find(), find_all(), parents, children, and siblings.
  name: Tree Navigation API
- description: Automatically detects and handles document encoding using Unicode, Dammit, ensuring correct text extraction.
  name: Automatic Encoding Detection
- description: Full tree modification support including append, insert, extract, decompose, replace_with, wrap, and unwrap operations.
  name: Tree Modification
- description: Multiple output formatters including prettify(), get_text(), and custom formatters for controlled serialization.
  name: Output Formatting
finops:
- has_sources: false
  method: generated
  name: Beautiful Soup Finops
  primary_unit: request
  service_category: API
  slug: beautiful-soup-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/beautiful-soup.png
integrations:
- description: Python HTTP library used in combination with Beautiful Soup to fetch and parse web pages.
  name: Requests
- description: Python web crawling framework that can use Beautiful Soup selectors for content extraction.
  name: Scrapy
- description: Fast XML and HTML parsing library used as an alternate parser backend for Beautiful Soup.
  name: lxml
- description: Pure-Python HTML5 parser used with Beautiful Soup for browser-compatible HTML parsing.
  name: html5lib
- description: DataFrame library commonly used with Beautiful Soup to convert scraped HTML tables into structured data.
  name: Pandas
- description: Browser automation tool used with Beautiful Soup to scrape JavaScript-rendered pages.
  name: Selenium
layout: provider
modified: '2026-10-06'
name: Beautiful Soup
nav: Providers
network: true
overview: 'Beautiful Soup is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data Extraction, HTML Parsing, Python, Web Scraping, and XML Parsing.


  Beautiful Soup''s developer surface includes documentation, changelog, and 8 more developer resources.'
plans:
- name: Beautiful Soup Plans Pricing
  plan_count: 3
  slug: beautiful-soup-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
  name: Beautiful Soup Rate Limits
  slug: beautiful-soup-rate-limits
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 14.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.18
  coverage:
    artifact_dirs: 8
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 12.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/beautiful-soup/beautiful-soup-2026-06-20T173111.png
security:
- kind: domain-security
  name: Beautiful Soup Domain Security
  slug: beautiful-soup-domain-security
  summary_line: TLSv1.3 · DMARC
slug: beautiful-soup
tags:
- Data Extraction
- HTML Parsing
- Python
- Web Scraping
- XML Parsing
use_cases:
- description: Extract data from websites by parsing HTML pages with Beautiful Soup and navigating the DOM tree to find target elements.
  name: Web Scraping
- description: Mine structured data from HTML tables, lists, and other markup patterns across large numbers of web pages.
  name: Data Mining
- description: Extract article text, product information, or other content from web pages for NLP pipelines and data analysis.
  name: Content Extraction
- description: Automate data extraction from legacy HTML web interfaces that lack modern APIs.
  name: Screen Scraping Legacy Systems
- description: Parse and clean HTML documents by removing unwanted tags, scripts, and formatting.
  name: HTML Sanitization
- description: Parse and query XML documents using Beautiful Soup's tree navigation and search capabilities.
  name: XML Processing
website: https://www.crummy.com/software/BeautifulSoup/
---
